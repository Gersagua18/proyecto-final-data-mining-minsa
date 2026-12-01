"""Evaluación retrospectiva con configuraciones fijadas antes de consultar la prueba."""
from pathlib import Path
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
import argparse,csv,gzip,hashlib,importlib.util,json,pickle,platform,sys,time
from collections import defaultdict,Counter
from datetime import datetime,timezone
BASE=Path(__file__).resolve().parent.parent
WINDOWS=('T2025_S1','T2025_S2','C2026_PARCIAL')
LEVELS=('departamental','nacional')

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def dump(p,data):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
def csvsave(p,rows):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def metrics(rows):
 n=len(rows);total=sum(float(r['real']) for r in rows);err=[float(r['pronostico'])-float(r['real']) for r in rows]
 sae=sum(abs(x) for x in err);se=sum(err)
 return dict(n=n,volumen_real=total,mae=sae/n,wape=100*sae/total if total else None,sae=sae,sesgo_medio=se/n,sesgo_pct=100*se/total if total else None,cobertura_95=100*sum(float(r['limite_inferior_95'])<=float(r['real'])<=float(r['limite_superior_95']) for r in rows)/n,amplitud_media_95=sum(float(r['limite_superior_95'])-float(r['limite_inferior_95']) for r in rows)/n,amplitud_relativa_pct=100*sum(float(r['limite_superior_95'])-float(r['limite_inferior_95']) for r in rows)/total if total else None)
def seed(nivel,sid,j):return int(hashlib.sha256((nivel+sid).encode()).hexdigest()[:8],16)%1000000+42+j

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--fase3',type=Path,default=BASE.parent/'Fase_03_Preparacion_Datos');ap.add_argument('--fase4',type=Path,default=BASE.parent/'Fase_04_Modelado');args=ap.parse_args();f3=args.fase3.resolve();f4=args.fase4.resolve()
 for folder in ('configuracion','resultados','predicciones','graficos'):(BASE/folder).mkdir(exist_ok=True)
 sys.path.insert(0,str(f4/'programacion'));import modelos_pronostico as api
 import numpy as np,scipy,statsmodels
 spec=importlib.util.spec_from_file_location('datos_temporales',f3/'programacion/datos_temporales.py');temporal=importlib.util.module_from_spec(spec);spec.loader.exec_module(temporal)
 frozen=json.loads((f4/'configuracion/seleccion_congelada.json').read_text(encoding='utf-8'));protocol=json.loads((f4/'configuracion/protocolo_modelado.json').read_text(encoding='utf-8'))
 assert frozen['ultimo_mes_usado']=='2024-12' and frozen['protocolo_sha256']==sha(f4/'configuracion/protocolo_modelado.json')
 selection=frozen['seleccion'];assert len(selection)==26
 files=[f4/'configuracion/seleccion_congelada.json',f4/'configuracion/protocolo_modelado.json',f4/'programacion/modelos_pronostico.py',f4/'predicciones/reservados_2025_S1_sin_objetivos.csv',f3/'programacion/datos_temporales.py',f3/'datos_preparados/protocolo_temporal.json']
 for s in selection:
  model=f4/s['archivo_modelo'];assert sha(model)==s['sha256_modelo'];files.append(model)
 for code in WINDOWS:
  for nivel in LEVELS:
   for name in ('historia','entradas','objetivos'):files.append(f3/'datos_preparados/ventanas'/code/nivel/(name+'.csv'))
 source=[dict(fase='4' if p.is_relative_to(f4) else '3',archivo=p.relative_to(f4 if p.is_relative_to(f4) else f3).as_posix(),sha256=sha(p)) for p in files]
 evaluation_protocol=dict(fecha='2026-11-30',seleccion_sha256=sha(f4/'configuracion/seleccion_congelada.json'),ventanas=list(WINDOWS),prueba_principal='2025',contraste_secundario='2026-01 a 2026-05',horizontes=[6,6,5],busqueda_nueva=False,regla_respaldo='REF_12 ante fallo de ajuste o intervalos; no sustituir por un candidato elegido con errores de prueba.',reutilizar_primer_semestre='Predicciones inmutables de fase 4',semillas='Fase 4 j=2 para T2025_S1; j=3 para T2025_S2; j=4 para C2026_PARCIAL; SHA256(nivel+id) módulo 1000000 +42+j',exito_precision='WAPE conjunto territorial 2025 estrictamente menor que referencia; sin umbral adicional.',incertidumbre='Reportar método, cobertura y amplitud del 95 % nominal; no fijar umbral retrospectivo.',sesgo='pronóstico menos observado; valores positivos indican sobreestimación.',limite='Corte único retrospectivo; datos de prueba ya construidos y verificados en fase 3. No evaluación ciega ni preregistro.')
 dump(BASE/'configuracion/protocolo_evaluacion.json',evaluation_protocol)
 contract=BASE/'configuracion/contrato_evaluacion.json'
 if contract.exists():raise RuntimeError('Existe una evaluación; repetir en otra carpeta para preservar resultados.')
 dump(contract,dict(inicio_utc=datetime.now(timezone.utc).isoformat(),insumos=source,protocolo_sha256=sha(BASE/'configuracion/protocolo_evaluacion.json'),programa_sha256=sha(__file__),criterio_fijado_antes_de_metricas=True))
 reserved=read(f4/'predicciones/reservados_2025_S1_sin_objetivos.csv');assert len(reserved)==156 and all('real' not in r for r in reserved)
 predictions=[];logs=[];parameters=[];started=time.monotonic()
 allowed=set(str((f3/'datos_preparados/protocolo_temporal.json').resolve()).lower() for _ in [0])
 for code in WINDOWS:
  for nivel in LEVELS:
   for name in ('historia','entradas','objetivos'):allowed.add(str((f3/'datos_preparados/ventanas'/code/nivel/(name+'.csv')).resolve()).lower())
 reads=set()
 def audit(event,args):
  if event!='open' or not isinstance(args[0],(str,bytes,os.PathLike)):return
  path=str(Path(os.fsdecode(args[0])).resolve()).lower()
  if path.startswith(str(f3).lower()+os.sep):
   if path not in allowed:raise PermissionError('Archivo de fase 3 fuera del protocolo de evaluación: '+path)
   reads.add(path)
 sys.addaudithook(audit)
 for j,code in enumerate(WINDOWS):
  for nivel in LEVELS:
   entry=temporal.cargar_entrada(code,nivel,base=f3);groups=defaultdict(list)
   for r in entry['historia']:groups[r['id_serie']].append(r)
   pending=[]
   for s in [x for x in selection if x['nivel']==nivel]:
    sid=s['id_serie'];history=groups[sid];config=json.loads(s['configuracion_json']);fallback='';bundle=None
    common=dict(nivel=nivel,id_serie=sid,departamento=s['departamento'],ventana=code,uso='prueba' if j<2 else 'contraste',origen=entry['origen'])
    if j==0:
     file=f4/s['archivo_modelo']
     with gzip.open(file,'rb') as f:bundle=pickle.load(f)
     assert bundle['sha256_historia']==api.huella_historia(history) and bundle['configuracion']==config
     ss=sorted([r for r in reserved if (r['nivel'],r['id_serie'])==(nivel,sid)],key=lambda r:int(r['horizonte']))
     actual=config;source_name='pronostico_guardado_fase4';warns=bundle['advertencias'];point_seed=int(ss[0]['semilla'])
     fc=dict(pronostico=np.array([float(r['pronostico']) for r in ss]),limite_inferior=np.array([float(r['limite_inferior_95']) for r in ss]),limite_superior=np.array([float(r['limite_superior_95']) for r in ss]),metodo_intervalo=ss[0]['metodo_intervalo'])
    else:
     actual=config;point_seed=seed(nivel,sid,j+2);source_name='reajuste_configuracion_fija'
     try:
      bundle=api.ajustar(history,config,entry['origen']);fc=api.pronosticar(bundle,entry['horizonte'],semilla=point_seed,repeticiones=2000)
     except Exception as exc:
      fallback=type(exc).__name__+': '+str(exc);actual=protocol['candidatos'][0]
      bundle=api.ajustar(history,actual,entry['origen']);fc=api.pronosticar(bundle,entry['horizonte'],semilla=point_seed,repeticiones=2000)
     warns=bundle['advertencias']
    assert bundle['origen']==entry['origen'] and bundle['periodos'][-1]==entry['origen']
    logs.append(dict(**common,candidato_fijo=config['id'],candidato_aplicado=actual['id'],familia_aplicada=actual['familia'],n_historia=len(history),sha256_historia=api.huella_historia(history),procedencia=source_name,convergio=bundle['convergio'],respaldo=bool(fallback),causa_respaldo=fallback,advertencias=' || '.join(warns),semilla=point_seed))
    for param in api.parametros(bundle):parameters.append(dict(**common,candidato_aplicado=actual['id'],factor_escala=bundle['escala_entrenamiento'],**param))
    ref_bundle=api.ajustar(history,protocol['candidatos'][0],entry['origen']);ref_fc=api.pronosticar(ref_bundle,entry['horizonte'])
    for strategy,c,forecast,sem in [('seleccion',actual,fc,point_seed),('referencia',protocol['candidatos'][0],ref_fc,0)]:
     for k in range(entry['horizonte']):
      pending.append(dict(**common,estrategia=strategy,candidato_fijo=config['id'],candidato_aplicado=c['id'],familia_aplicada=c['familia'],fecha_mes=api.avanzar(entry['origen'],k+1)+'-01',horizonte=k+1,pronostico=float(forecast['pronostico'][k]),limite_inferior_95=float(forecast['limite_inferior'][k]),limite_superior_95=float(forecast['limite_superior'][k]),metodo_intervalo=forecast['metodo_intervalo'],semilla=sem,respaldo=bool(fallback) if strategy=='seleccion' else False))
   # Se consultan objetivos después de producir todos los pronósticos de nivel/ventana.
   targets=temporal.cargar_objetivos(code,nivel,permitir_prueba=True,base=f3);lookup={(r['id_serie'],r['fecha_mes']):r['nacidos_vivos'] for r in targets}
   for row in pending:
    row['real']=lookup[(row['id_serie'],row['fecha_mes'])];row['error']=row['pronostico']-row['real'];row['error_absoluto']=abs(row['error']);row['dentro_intervalo_95']=row['limite_inferior_95']<=row['real']<=row['limite_superior_95'];predictions.append(row)
   print(json.dumps(dict(ventana=code,nivel=nivel,observaciones=len(targets),respaldos=sum(x['respaldo'] for x in logs if x['ventana']==code and x['nivel']==nivel)),ensure_ascii=False),flush=True)
 csvsave(BASE/'predicciones/evaluacion_2025_y_contraste_2026.csv',predictions);csvsave(BASE/'resultados/ejecuciones_por_origen.csv',logs);csvsave(BASE/'resultados/parametros_reajustes.csv',parameters)
 aggregate=[];territory=[];horizons=[];comparisons=[]
 for strategy in ('seleccion','referencia'):
  for nivel in LEVELS:
   for period,codes in [('PRUEBA_2025',WINDOWS[:2]),('T2025_S1',WINDOWS[:1]),('T2025_S2',WINDOWS[1:2]),('CONTRASTE_2026',WINDOWS[2:])]:
    rows=[r for r in predictions if r['estrategia']==strategy and r['nivel']==nivel and r['ventana'] in codes]
    aggregate.append(dict(periodo=period,nivel=nivel,estrategia=strategy,**metrics(rows)))
   for period,codes in [('PRUEBA_2025',WINDOWS[:2]),('CONTRASTE_2026',WINDOWS[2:])]:
    rows=[r for r in predictions if r['estrategia']==strategy and r['nivel']==nivel and r['ventana'] in codes]
    for sid in sorted({r['id_serie'] for r in rows}):
     data=[r for r in rows if r['id_serie']==sid];territory.append(dict(periodo=period,nivel=nivel,id_serie=sid,departamento=data[0]['departamento'],estrategia=strategy,**metrics(data)))
    for horizon in sorted({r['horizonte'] for r in rows}):horizons.append(dict(periodo=period,nivel=nivel,estrategia=strategy,horizonte=horizon,**metrics([r for r in rows if r['horizonte']==horizon])))
 for period in ('PRUEBA_2025','CONTRASTE_2026'):
  for s in selection:
   chosen=next(r for r in territory if (r['periodo'],r['nivel'],r['id_serie'],r['estrategia'])==(period,s['nivel'],s['id_serie'],'seleccion'));ref=next(r for r in territory if (r['periodo'],r['nivel'],r['id_serie'],r['estrategia'])==(period,s['nivel'],s['id_serie'],'referencia'))
   difference=ref['wape']-chosen['wape'];state='mejora' if difference>1e-9 else 'empeora' if difference< -1e-9 else 'iguala'
   comparisons.append(dict(periodo=period,nivel=s['nivel'],id_serie=s['id_serie'],departamento=s['departamento'],candidato_fijo=s['candidato'],wape_seleccion=chosen['wape'],wape_referencia=ref['wape'],mae_seleccion=chosen['mae'],mae_referencia=ref['mae'],mejora_wape_puntos=difference,mejora_relativa_pct=100*difference/ref['wape'] if ref['wape'] else None,resultado=state,cobertura_95=chosen['cobertura_95'],amplitud_media_95=chosen['amplitud_media_95'],sesgo_pct=chosen['sesgo_pct'],sae_seleccion=chosen['sae'],sae_referencia=ref['sae']))
 for name,data in [('metricas_por_periodo',aggregate),('metricas_por_territorio',territory),('metricas_por_horizonte',horizons),('comparacion_con_referencia',comparisons)]:csvsave(BASE/'resultados'/(name+'.csv'),data)
 seltest=next(r for r in aggregate if (r['periodo'],r['nivel'],r['estrategia'])==('PRUEBA_2025','departamental','seleccion'));reftest=next(r for r in aggregate if (r['periodo'],r['nivel'],r['estrategia'])==('PRUEBA_2025','departamental','referencia'))
 result=dict(fecha='2026-11-30',evaluacion_completada=True,configuraciones_fijas=26,ejecuciones_seleccion=len(logs),filas_predicciones=len(predictions),respaldos=sum(x['respaldo'] for x in logs),objetivos_2025_usados_ahora=True,busqueda_nueva=False,criterio_precision_cumplido=seltest['wape']<reftest['wape'],resultado_territorios_2025=dict(Counter(r['resultado'] for r in comparisons if r['periodo']=='PRUEBA_2025' and r['nivel']=='departamental')),metricas=aggregate,lecturas_fase3=sorted(reads),paquetes=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,statsmodels=statsmodels.__version__),segundos=time.monotonic()-started,seleccion_sha256_antes=frozen and evaluation_protocol['seleccion_sha256'],seleccion_sha256_despues=sha(f4/'configuracion/seleccion_congelada.json'))
 assert result['seleccion_sha256_antes']==result['seleccion_sha256_despues']
 dump(BASE/'resultados/resumen_evaluacion.json',result);print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)
if __name__=='__main__':main()
