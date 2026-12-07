"""Reajusta las configuraciones evaluadas para la demostración histórica, sin objetivos."""
from pathlib import Path
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[name]='1'
import argparse,csv,gzip,hashlib,importlib.util,json,pickle,sys,time
from datetime import datetime,timezone
from collections import defaultdict,Counter
BASE=Path(__file__).resolve().parent.parent

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def dump(p,d):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
def write(p,rows):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def seed(level,sid):return int(hashlib.sha256((level+sid).encode()).hexdigest()[:8],16)%1000000+47

def main():
 global BASE
 ap=argparse.ArgumentParser();ap.add_argument('--proyecto',type=Path,default=BASE.parent);ap.add_argument('--ventana',default='DEMO2026');ap.add_argument('--salida',type=Path,default=BASE);args=ap.parse_args();BASE=args.salida.resolve();root=args.proyecto.resolve();f3=root/'Fase_03_Preparacion_Datos';f4=root/'Fase_04_Modelado';f5=root/'Fase_05_Evaluacion'
 if BASE.exists():raise FileExistsError('La salida ya existe. Usa --salida con una carpeta nueva.')
 if BASE.is_relative_to(root) and not BASE.is_relative_to(root/'Repeticiones'):
  raise ValueError('Dentro del proyecto, crea la repetición en una subcarpeta nueva de Repeticiones.')
 sys.path.insert(0,str(f4/'programacion'));import modelos_pronostico as api
 spec=importlib.util.spec_from_file_location('datos_temporales',f3/'programacion/datos_temporales.py');dt=importlib.util.module_from_spec(spec);spec.loader.exec_module(dt)
 tc=json.loads((f3/'datos_preparados/protocolo_temporal.json').read_text(encoding='utf-8'));window=next(w for w in tc['ventanas'] if w['codigo']==args.ventana);origin=window['origen'];horizon=window['horizonte'];n_history=window['meses_historia'];assert window['uso']=='demostracion' and not window['objetivos_disponibles'] and origin==tc['corte'] and horizon==6
 selection_path=f4/'configuracion/seleccion_congelada.json';selection=json.loads(selection_path.read_text(encoding='utf-8'))['seleccion'];reference=json.loads((f4/'configuracion/protocolo_modelado.json').read_text(encoding='utf-8'))['candidatos'][0]
 for name in ('modelos','datos','resultados','configuracion','graficos','tablero/assets'):(BASE/name).mkdir(parents=True,exist_ok=True)
 if (BASE/'configuracion/contrato_demostracion.json').exists():raise RuntimeError('Existe demostración fijada. Repetir en una carpeta nueva para conservar esta versión.')
 code_snapshot=BASE/'configuracion/codigo_ejecucion.txt'
 code_snapshot.write_bytes(Path(__file__).read_bytes())
 inputs=[selection_path,f4/'programacion/modelos_pronostico.py',f3/'programacion/datos_temporales.py',f3/'datos_preparados/protocolo_temporal.json']
 for level in ('departamental','nacional'):
  for name in ('historia','entradas'):inputs.append(f3/'datos_preparados/ventanas'/args.ventana/level/(name+'.csv'))
 dump(BASE/'configuracion/contrato_demostracion.json',dict(fecha='2026-11-30',ejecutado_utc=datetime.now(timezone.utc).isoformat(),origen=origin,horizonte=horizon,uso='Demostración histórica académica',seleccion_sha256=sha(selection_path),codigo_sha256=sha(__file__),archivo_codigo_ejecucion='configuracion/codigo_ejecucion.txt',insumos=[dict(archivo=p.relative_to(root).as_posix(),sha256=sha(p)) for p in inputs],ventana=args.ventana,regla_respaldo='REF_12 si falla ajuste o intervalos, sin nueva búsqueda.',objetivos_observados=False))
 predictions=[];logs=[];params=[];totals=[];history_export=[];start=time.monotonic()
 # La lista cerrada impide consultar otras ventanas u objetivos durante el reajuste.
 allowed={str(p.resolve()).lower() for p in inputs if p.is_relative_to(f3)};reads=set()
 def audit(event,args):
  if event!='open' or not isinstance(args[0],(str,bytes,os.PathLike)):return
  path=str(Path(os.fsdecode(args[0])).resolve()).lower()
  if path.startswith(str(f3.resolve()).lower()+os.sep):
   if path not in allowed:raise PermissionError('Lectura fuera de la demostración: '+path)
   reads.add(path)
 sys.addaudithook(audit)
 for level in ('departamental','nacional'):
  entry=dt.cargar_entrada(args.ventana,level,base=f3);byid=defaultdict(list)
  for r in entry['historia']:byid[r['id_serie']].append(r);history_export.append(dict(nivel=level,**r))
  assert entry['origen']==origin and entry['horizonte']==horizon
  for s in [x for x in selection if x['nivel']==level]:
   sid=s['id_serie'];hist=byid[sid];config=json.loads(s['configuracion_json']);assert len(hist)==n_history
   actual=config;reason=''
   try:
    model=api.ajustar(hist,config,origin);fc=api.pronosticar(model,horizon,semilla=seed(level,sid),repeticiones=2000)
   except Exception as exc:
    reason=type(exc).__name__+': '+str(exc);actual=reference;model=api.ajustar(hist,reference,origin);fc=api.pronosticar(model,horizon,semilla=seed(level,sid),repeticiones=2000)
   ref_model=api.ajustar(hist,reference,origin);ref=api.pronosticar(ref_model,horizon,semilla=seed(level,sid))
   path=BASE/'modelos'/(level+'_'+sid+'.pkl.gz')
   with gzip.open(path,'wb') as f:pickle.dump(model,f,protocol=pickle.HIGHEST_PROTOCOL)
   common=dict(nivel=level,id_serie=sid,departamento=s['departamento'],origen=origin)
   logs.append(dict(**common,candidato_fijo=config['id'],candidato_aplicado=actual['id'],familia=actual['familia'],n_historia=n_history,sha256_historia=api.huella_historia(hist),respaldo=bool(reason),causa_respaldo=reason,advertencias=' || '.join(model['advertencias']),semilla=seed(level,sid),archivo_modelo=path.relative_to(BASE).as_posix(),sha256_modelo=sha(path)))
   for param in api.parametros(model):params.append(dict(**common,candidato_aplicado=actual['id'],factor_escala=model['escala_entrenamiento'],**param))
   for h in range(horizon):predictions.append(dict(**common,fecha_mes=api.avanzar(origin,h+1)+'-01',horizonte=h+1,candidato_fijo=config['id'],candidato_aplicado=actual['id'],familia=actual['familia'],pronostico=float(fc['pronostico'][h]),limite_inferior_95=float(fc['limite_inferior'][h]),limite_superior_95=float(fc['limite_superior'][h]),referencia=float(ref['pronostico'][h]),referencia_inferior_95=float(ref['limite_inferior'][h]),referencia_superior_95=float(ref['limite_superior'][h]),metodo_intervalo=fc['metodo_intervalo'],semilla=seed(level,sid),respaldo=bool(reason)))
   totals.append(dict(**common,candidato_aplicado=actual['id'],total_puntual_seis_meses=float(sum(fc['pronostico'])),promedio_mensual=float(sum(fc['pronostico'])/horizon),referencia_total=float(sum(ref['pronostico'])),intervalo_conjunto='No calculado; no sumar límites como si fueran intervalo conjunto.'))
   print(json.dumps(dict(territorio=s['departamento'],modelo=actual['id'],respaldo=bool(reason)),ensure_ascii=False),flush=True)
 write(BASE/'datos/pronosticos_demostracion.csv',predictions);write(BASE/'datos/historico_2015_2026.csv',history_export);write(BASE/'resultados/reajustes_demostracion.csv',logs);write(BASE/'resultados/parametros_demostracion.csv',params);write(BASE/'resultados/totales_puntuales_por_territorio.csv',totals)
 frozen=dict(origen=origin,corte=tc['corte'],primer_mes=api.avanzar(origin,1),ultimo_mes=api.avanzar(origin,horizon),horizonte=horizon,caracter='Demostración histórica académica',seleccion_original_sha256=sha(selection_path),modelos=logs)
 dump(BASE/'configuracion/modelos_demostracion.json',frozen)
 result=dict(fecha='2026-11-30',modelos=26,pronosticos=len(predictions),filas_historia=len(history_export),origen=origin,horizonte=horizon,respaldos=sum(bool(r['causa_respaldo']) for r in logs),familias=dict(Counter(r['familia'] for r in logs)),objetivos_demo_consultados=False,metricas_demo_calculadas=False,lecturas_fase3=sorted(reads),seleccion_intacta=sha(selection_path)==json.loads((BASE/'configuracion/contrato_demostracion.json').read_text(encoding='utf-8'))['seleccion_sha256'],segundos=time.monotonic()-start)
 dump(BASE/'resultados/resumen_demostracion.json',result);print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
