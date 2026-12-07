"""Verifica la demostración contra modelos, entradas cerradas y resultados evaluados."""
from pathlib import Path
import argparse,csv,json,hashlib,gzip,pickle,sys,math,os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
BASE=Path(__file__).resolve().parent.parent

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--proyecto',type=Path,default=BASE.parent);ap.add_argument('--fase6',type=Path,default=BASE);args=ap.parse_args();root=args.proyecto;f=args.fase6
 sys.path.insert(0,str(root/'Fase_04_Modelado/programacion'));import modelos_pronostico as api
 import numpy as np
 meta=json.loads((f/'configuracion/modelos_demostracion.json').read_text(encoding='utf-8'));contract=json.loads((f/'configuracion/contrato_demostracion.json').read_text(encoding='utf-8'));payload=json.loads((f/'datos/datos_tablero.json').read_text(encoding='utf-8'));pred=read(f/'datos/pronosticos_demostracion.csv');history=read(f/'datos/historico_2015_2026.csv');tests=[]
 def check(name,ok):
  tests.append(dict(prueba=name,correcto=bool(ok)));print(name+': '+str(bool(ok)),flush=True)
  if not ok:raise AssertionError(name)
 check('Contrato: demostración sin objetivos',contract['objetivos_observados'] is False)
 check('Ocho insumos conservan SHA-256',len(contract['insumos'])==8 and all(sha(root/x['archivo'])==x['sha256'] for x in contract['insumos']))
 check('Programa coincide con ejecución registrada',sha(f/contract.get('archivo_codigo_ejecucion','programacion/generar_demostracion.py'))==contract['codigo_sha256'] and (not contract.get('revision_programacion') or sha(f/'programacion/generar_demostracion.py')==contract['revision_programacion']['codigo_actual_sha256']))
 check('26 modelos y 156 pronósticos únicos',len(meta['modelos'])==26 and len(pred)==156 and len({(r['nivel'],r['id_serie'],r['fecha_mes']) for r in pred})==156)
 check('Sin columna de objetivo futuro','real' not in pred[0] and 'observado' not in pred[0])
 check('137 meses por serie; 3562 filas',len(history)==3562 and all(sum((h['nivel'],h['id_serie'])==(m['nivel'],m['id_serie']) for h in history)==137 for m in meta['modelos']))
 check('Puntos e intervalos finitos, ordenados y no negativos',all(all(math.isfinite(float(r[k])) for k in ('pronostico','limite_inferior_95','limite_superior_95')) and 0<=float(r['limite_inferior_95'])<=float(r['pronostico'])<=float(r['limite_superior_95']) for r in pred))
 for m in meta['modelos']:
  path=f/m['archivo_modelo'];check('Modelo íntegro '+m['id_serie'],sha(path)==m['sha256_modelo'])
  with gzip.open(path,'rb') as file:model=pickle.load(file)
  rows=[r for r in pred if (r['nivel'],r['id_serie'])==(m['nivel'],m['id_serie'])];hist=[r for r in history if (r['nivel'],r['id_serie'])==(m['nivel'],m['id_serie'])]
  fc=api.pronosticar(model,6,semilla=m['semilla'],repeticiones=2000)
  check('Reproducción seis puntos e intervalos '+m['id_serie'],all(np.allclose(fc[a],[float(r[b]) for r in rows],rtol=1e-10,atol=1e-8) for a,b in [('pronostico','pronostico'),('limite_inferior','limite_inferior_95'),('limite_superior','limite_superior_95')]))
  check('Origen, historia y referencia anual '+m['id_serie'],model['origen']==meta['origen'] and api.huella_historia(hist)==m['sha256_historia'] and all(float(r['referencia'])==int(hist[-12+i]['nacidos_vivos']) for i,r in enumerate(rows)))
 check('Tablero: 26 ámbitos y sin observaciones de demostración',len(payload['territorios'])==26 and all(len(t['demo'])==6 and all(r['real'] is None for r in t['demo']) for t in payload['territorios']))
 check('Tablero reproduce puntos e intervalos de los CSV',all(all(float(source[k])==r[kk] for k,kk in [('pronostico','pronostico'),('limite_inferior_95','inferior'),('limite_superior_95','superior')]) for t in payload['territorios'] for r in t['demo'] for source in pred if (source['nivel'],source['id_serie'],source['fecha_mes'][:7])==(t['nivel'],t['id'],r['mes'])))
 check('Separación territorial y nacional; volumen completo',payload['meta']['registros']==5065065 and payload['meta']['domicilio_desconocido']==9181 and sum(t['nivel']=='nacional' for t in payload['territorios'])==1)
 for phase,name in [('Fase_04_Modelado','manifiesto_modelado.json'),('Fase_05_Evaluacion','manifiesto_evaluacion.json')]:
  manifest=json.loads((root/phase/name).read_text(encoding='utf-8-sig'));files=manifest if isinstance(manifest,list) else manifest.get('archivos',[])
  # Los manifiestos fijan las rutas relativas a su propia fase.
  ok=all(sha(root/phase/r['archivo'])==r['sha256'] for r in files)
  check('Conservación de '+phase, bool(files) and ok)
 result=dict(correcto=True,pruebas=len(tests),pronosticos_reproducidos=156,detalle=tests)
 (f/'resultados/verificacion_despliegue.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({k:v for k,v in result.items() if k!='detalle'},ensure_ascii=False))
if __name__=='__main__':main()
