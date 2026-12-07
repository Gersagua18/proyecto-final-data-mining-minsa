"""Entrenamiento y selección CRISP-DM: solo validación 2024, sin objetivos de prueba."""
from pathlib import Path
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[name]='1'
import argparse,csv,gzip,hashlib,importlib.util,json,pickle,platform,sys,time
from collections import defaultdict,Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from datetime import datetime,timezone
import modelos_pronostico as api
import numpy as np
BASE=Path(__file__).resolve().parent.parent
VALIDACION=('V2024_S1','V2024_S2')
NIVELES=('departamental','nacional')

def leer_json(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def guardar(p,data):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def csv_guardar(p,rows,fields=None):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields or list(rows[0]));w.writeheader();w.writerows(rows)
def complejidad(c):
 if c['familia']=='REFERENCIA':return 0
 if c['familia']=='ETS':return 2+int(c['trend'] is not None)+int(c['damped_trend'])
 return sum(c['order'])+sum(c['seasonal_order'][:3])+int(c['trend']=='c')
def semilla(nivel,sid,j):return int(hashlib.sha256((nivel+sid).encode()).hexdigest()[:8],16)%1000000+42+j

def insumos(f3):
 spec=importlib.util.spec_from_file_location('datos_temporales',f3/'programacion/datos_temporales.py')
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 # Lista cerrada: evita leer objetivos de 2025/2026 y paneles con períodos futuros.
 allowed={str((f3/'programacion/datos_temporales.py').resolve()).lower(),str((f3/'datos_preparados/protocolo_temporal.json').resolve()).lower()}
 for nivel in NIVELES:
  for ventana in VALIDACION:
   for nombre in ('historia','entradas','objetivos'):allowed.add(str((f3/'datos_preparados/ventanas'/ventana/nivel/(nombre+'.csv')).resolve()).lower())
 reads=set();f3norm=str(f3.resolve()).lower()+os.sep
 def audit(event,args):
  if event!='open' or not isinstance(args[0],(str,bytes,os.PathLike)):return
  p=str(Path(os.fsdecode(args[0])).resolve()).lower()
  if p.startswith(f3norm):
   if p not in allowed:raise PermissionError('Lectura fuera de los insumos permitidos de fase 4: '+p)
   reads.add(p)
 sys.addaudithook(audit)
 groups={};files=[]
 for nivel in NIVELES:
  for ventana in VALIDACION:
   d=module.cargar_entrada(ventana,nivel,base=f3)
   targets=module.cargar_objetivos(ventana,nivel,base=f3)
   h=defaultdict(list);x=defaultdict(list);y=defaultdict(list)
   for r in d['historia']:h[r['id_serie']].append(r)
   for r in d['entradas']:x[r['id_serie']].append(r)
   for r in targets:y[r['id_serie']].append(r)
   for sid in h:
    g=groups.setdefault((nivel,sid),dict(nivel=nivel,id_serie=sid,departamento=h[sid][0]['departamento'],ventanas=[]))
    assert len(h[sid])==(108 if ventana=='V2024_S1' else 114)
    assert [r['fecha_mes'] for r in x[sid]]==[r['fecha_mes'] for r in y[sid]]
    g['ventanas'].append(dict(codigo=ventana,origen=d['origen'],historia=h[sid],entradas=x[sid],objetivos=y[sid]))
   for nombre in ('historia','entradas','objetivos'):
    path=f3/'datos_preparados/ventanas'/ventana/nivel/(nombre+'.csv')
    files.append(dict(archivo=path.relative_to(f3).as_posix(),sha256=sha(path)))
 assert len(groups)==26
 return list(groups.values()),files,reads

def evaluar_serie(payload):
 p=payload['protocolo'];nivel=payload['nivel'];sid=payload['id_serie'];nombre=payload['departamento']
 common=dict(nivel=nivel,id_serie=sid,departamento=nombre)
 logs=[];scores=[];pred=[];start=time.monotonic()
 for c in p['candidatos']:
  current=[];ok=0
  for fold in payload['ventanas']:
   t=time.monotonic();log=dict(**common,candidato=c['id'],familia=c['familia'],ventana=fold['codigo'],origen=fold['origen'],n_entrenamiento=len(fold['historia']),sha256_historia=api.huella_historia(fold['historia']),estado='no_elegible',convergio=False,advertencias='',error='',aic='',parametros_json='',segundos=0.)
   try:
    bundle=api.ajustar(fold['historia'],c,fold['origen'])
    fc=api.pronosticar(bundle,6,intervalos=False)
    # La API de ajuste y pronóstico solo recibe historia; los objetivos se usan aquí.
    for j,target in enumerate(fold['objetivos']):
     r=dict(**common,candidato=c['id'],familia=c['familia'],ventana=fold['codigo'],origen=fold['origen'],fecha_mes=target['fecha_mes'],horizonte=j+1,real=target['nacidos_vivos'],pronostico=float(fc['pronostico'][j]),pronostico_sin_restriccion=float(fc['pronostico_sin_restriccion'][j]))
     r['error_absoluto']=abs(r['real']-r['pronostico']);current.append(r);pred.append(r)
    fit=bundle['ajuste'];aic=float(fit.aic) if fit is not None else None
    log.update(estado='correcto',convergio=True,advertencias=' || '.join(bundle['advertencias']),aic=aic if aic is not None and np.isfinite(aic) else '',parametros_json=json.dumps(api.parametros(bundle),ensure_ascii=False));ok+=1
   except Exception as exc:
    details=getattr(exc,'details',{})
    log.update(error=type(exc).__name__+': '+str(exc),advertencias=' || '.join(details.get('advertencias',[])),convergio=details.get('convergio',False))
   log['segundos']=time.monotonic()-t;logs.append(log)
  eligible=(ok==2 and len(current)==12)
  m=api.metricas([r['real'] for r in current],[r['pronostico'] for r in current]) if eligible else {}
  scores.append(dict(**common,candidato=c['id'],familia=c['familia'],elegible=eligible,ventanas_correctas=ok,n=len(current),mae=m.get('mae',''),wape=m.get('wape',''),sae=m.get('sae',''),suma_real=m.get('suma_real',''),complejidad=complejidad(c)))
 reference=next(s for s in scores if s['candidato']=='REF_12');assert reference['elegible']
 candidates=[s for s in scores if s['elegible'] and s['candidato']!='REF_12' and s['wape']<reference['wape']-p['tolerancia_mejora_wape']]
 winner=min(candidates,key=lambda s:(s['wape'],s['mae'],s['complejidad'],s['candidato'])) if candidates else reference
 config=next(c for c in p['candidatos'] if c['id']==winner['candidato']);initial=config['id']
 # Ya finalizada la selección con 2024, reajustamos hasta diciembre de ese año.
 final_history=list(payload['ventanas'][1]['historia'])
 for target in payload['ventanas'][1]['objetivos']:
  final_history.append(dict(id_serie=sid,departamento=nombre,fecha_mes=target['fecha_mes'],nacidos_vivos=target['nacidos_vivos']))
 assert len(final_history)==120 and final_history[-1]['fecha_mes'][:7]=='2024-12'
 fallback=''
 try:
  final=api.ajustar(final_history,config,'2024-12')
  reserved_fc=api.pronosticar(final,6,semilla=semilla(nivel,sid,2),repeticiones=2000)
 except Exception as exc:
  fallback=type(exc).__name__+': '+str(exc);config=p['candidatos'][0];winner=reference
  final=api.ajustar(final_history,config,'2024-12');reserved_fc=api.pronosticar(final,6,semilla=semilla(nivel,sid,2))
 selected=[];baseline=[]
 for j,fold in enumerate(payload['ventanas']):
  for etiqueta,c,destino in (('seleccion',config,selected),('referencia',p['candidatos'][0],baseline)):
   model=api.ajustar(fold['historia'],c,fold['origen'])
   fc=api.pronosticar(model,6,semilla=semilla(nivel,sid,j),repeticiones=2000)
   for k,target in enumerate(fold['objetivos']):
    destino.append(dict(**common,candidato=c['id'],familia=c['familia'],ventana=fold['codigo'],origen=fold['origen'],fecha_mes=target['fecha_mes'],horizonte=k+1,real=target['nacidos_vivos'],pronostico=float(fc['pronostico'][k]),limite_inferior_95=float(fc['limite_inferior'][k]),limite_superior_95=float(fc['limite_superior'][k]),semilla=semilla(nivel,sid,j),metodo_intervalo=fc['metodo_intervalo']))
 model_path=BASE/'modelos'/(nivel+'_'+sid+'.pkl.gz')
 with gzip.open(model_path,'wb') as f:pickle.dump(final,f,protocol=pickle.HIGHEST_PROTOCOL)
 reserved=[]
 for k in range(6):reserved.append(dict(**common,candidato=config['id'],familia=config['familia'],origen='2024-12',fecha_mes=api.avanzar('2024-12',k+1)+'-01',horizonte=k+1,pronostico=float(reserved_fc['pronostico'][k]),conteo_presentacion=int(np.floor(reserved_fc['pronostico'][k]+.5)),limite_inferior_95=float(reserved_fc['limite_inferior'][k]),limite_superior_95=float(reserved_fc['limite_superior'][k]),semilla=semilla(nivel,sid,2),metodo_intervalo=reserved_fc['metodo_intervalo']))
 selection=dict(**common,candidato=config['id'],familia=config['familia'],ganador_validacion=initial,motivo='respaldo_por_fallo_refit' if fallback else 'mejora_validacion' if config['id']!='REF_12' else 'conservar_referencia',wape_validacion=winner['wape'],mae_validacion=winner['mae'],wape_referencia=reference['wape'],mae_referencia=reference['mae'],mejora_wape_puntos=reference['wape']-winner['wape'],mejora_relativa_pct=100*(reference['wape']-winner['wape'])/reference['wape'],fallback_refit=fallback,configuracion_json=json.dumps(config,ensure_ascii=False),archivo_modelo=model_path.relative_to(BASE).as_posix(),sha256_modelo=sha(model_path),sha256_historia_refit=final['sha256_historia'],n_refit=120,origen_refit='2024-12',advertencias_refit=' || '.join(final['advertencias']))
 params=[dict(**common,candidato=config['id'],factor_escala=final['escala_entrenamiento'],**r) for r in api.parametros(final)]
 diag=dict(**common,candidato=config['id'],familia=config['familia'],origen='2024-12',**api.diagnosticos(final))
 residuals=[]
 for r in final_history:residuals.append(dict(**common,fecha_mes=r['fecha_mes'],real=r['nacidos_vivos']))
 output=dict(seleccion=selection,ajustes=logs,comparacion=scores,predicciones=pred,seleccionadas=selected,referencia=baseline,reservados=reserved,parametros=params,diagnostico=diag,segundos=time.monotonic()-start)
 guardar(BASE/'resultados/series'/(nivel+'_'+sid+'.json'),output)
 return output

def metricas_grupo(rows):
 m=api.metricas([r['real'] for r in rows],[r['pronostico'] for r in rows])
 m.update(cobertura_95=100*sum(r['limite_inferior_95']<=r['real']<=r['limite_superior_95'] for r in rows)/len(rows),amplitud_media_95=sum(r['limite_superior_95']-r['limite_inferior_95'] for r in rows)/len(rows))
 return m

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--fase3',type=Path,default=BASE.parent/'Fase_03_Preparacion_Datos');ap.add_argument('--procesos',type=int,default=2);args=ap.parse_args()
 ppath=BASE/'configuracion/protocolo_modelado.json';p=leer_json(ppath)
 payloads,files,reads=insumos(args.fase3)
 signature=hashlib.sha256(json.dumps(dict(protocolo=sha(ppath),insumos=files,codigo=[sha(Path(__file__)),sha(Path(api.__file__))]),sort_keys=True).encode()).hexdigest()
 contract=BASE/'configuracion/contrato_ejecucion.json'
 if contract.exists():raise RuntimeError('Esta ejecución ya existe. Conservar su carpeta antes de repetir el experimento.')
 guardar(contract,dict(fecha_utc=datetime.now(timezone.utc).isoformat(),firma=signature,insumos=files,protocolo_sha256=sha(ppath),objetivos_prueba_permitidos=False))
 for payload in payloads:payload['protocolo']=p
 started=time.monotonic();outputs=[]
 with ProcessPoolExecutor(max_workers=args.procesos) as ex:
  tasks=[ex.submit(evaluar_serie,payload) for payload in payloads]
  for future in as_completed(tasks):
   result=future.result();outputs.append(result)
   print(json.dumps(dict(completadas=len(outputs),serie=result['seleccion']['departamento'],modelo=result['seleccion']['candidato'],wape=result['seleccion']['wape_validacion']),ensure_ascii=False),flush=True)
 outputs.sort(key=lambda r:(r['seleccion']['nivel'],r['seleccion']['id_serie']))
 def flat(k):return [r for o in outputs for r in o[k]]
 for name,key in [('comparacion_candidatos_2024','comparacion'),('ajustes_validacion','ajustes'),('seleccion_por_serie','seleccion')]:
  rows=[o[key] for o in outputs] if key=='seleccion' else flat(key)
  csv_guardar(BASE/'resultados'/(name+'.csv'),rows)
 csv_guardar(BASE/'resultados/parametros_modelos_refit.csv',flat('parametros'))
 csv_guardar(BASE/'resultados/diagnosticos_residuos.csv',[o['diagnostico'] for o in outputs])
 for name,key in [('validacion_todos_candidatos','predicciones'),('validacion_seleccionados','seleccionadas'),('validacion_referencia','referencia'),('reservados_2025_S1_sin_objetivos','reservados')]:csv_guardar(BASE/'predicciones'/(name+'.csv'),flat(key))
 aggregate=[];by_h=[]
 for etiqueta,key in [('seleccion','seleccionadas'),('referencia','referencia')]:
  for nivel in NIVELES:
   rows=[r for r in flat(key) if r['nivel']==nivel]
   for fold in ('CONJUNTO',)+VALIDACION:
    subset=rows if fold=='CONJUNTO' else [r for r in rows if r['ventana']==fold]
    aggregate.append(dict(estrategia=etiqueta,nivel=nivel,ventana=fold,**metricas_grupo(subset)))
   for h in range(1,7):by_h.append(dict(estrategia=etiqueta,nivel=nivel,horizonte=h,**metricas_grupo([r for r in rows if r['horizonte']==h])))
 csv_guardar(BASE/'resultados/metricas_validacion.csv',aggregate);csv_guardar(BASE/'resultados/metricas_horizonte.csv',by_h)
 selection=[o['seleccion'] for o in outputs]
 guardar(BASE/'configuracion/seleccion_congelada.json',dict(fecha_utc=datetime.now(timezone.utc).isoformat(),firma_ejecucion=signature,protocolo_sha256=sha(ppath),ultimo_mes_usado='2024-12',seleccion=selection,regla_prueba='Mantener configuraciones; reajustar parámetros hasta cada origen. Fallo de ajuste/intervalos: REF_12. No ampliar búsqueda.',objetivos_prueba_utilizados=False))
 import scipy,statsmodels,pandas,patsy
 guardar(BASE/'resultados/entorno_modelado.json',dict(python=platform.python_version(),numpy=np.__version__,pandas=pandas.__version__,scipy=scipy.__version__,statsmodels=statsmodels.__version__,patsy=patsy.__version__,procesos=args.procesos,hilos_blas_por_proceso=1))
 result=dict(fecha='2026-11-30',series=26,candidatos_por_serie=15,comparaciones=len(flat('comparacion')),ajustes_validacion=len(flat('ajustes')),ajustes_invalidos=sum(r['estado']!='correcto' for r in flat('ajustes')),seleccion_departamentos=dict(Counter(r['familia'] for r in selection if r['nivel']=='departamental')),refit_fallbacks=sum(bool(r['fallback_refit']) for r in selection),metricas=aggregate,objetivos_prueba_utilizados=False,lecturas_fase3=sorted(reads),segundos=time.monotonic()-started,firma=signature)
 guardar(BASE/'resultados/resumen_modelado.json',result)
 manifest=[]
 for folder in ('configuracion','resultados','predicciones','modelos','programacion'):
  for file in sorted((BASE/folder).rglob('*')):
   if file.is_file() and '__pycache__' not in file.parts:manifest.append(dict(archivo=file.relative_to(BASE).as_posix(),sha256=sha(file),bytes=file.stat().st_size))
 guardar(BASE/'manifiesto_modelado.json',manifest)
 print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)
if __name__=='__main__':main()
