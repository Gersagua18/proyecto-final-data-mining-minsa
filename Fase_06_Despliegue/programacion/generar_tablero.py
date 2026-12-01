"""Publica los agregados del proyecto en un tablero local sin dependencias web."""
from pathlib import Path
import argparse,csv,json,shutil
BASE=Path(__file__).resolve().parent.parent

def read(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--proyecto',type=Path,default=BASE.parent);ap.add_argument('--fase6',type=Path,default=BASE);args=ap.parse_args();root=args.proyecto;f6=args.fase6;f5=root/'Fase_05_Evaluacion';target=f6/'tablero';(target/'assets').mkdir(parents=True,exist_ok=True)
 meta=json.loads((f6/'configuracion/modelos_demostracion.json').read_text(encoding='utf-8'));history=read(f6/'datos/historico_2015_2026.csv');demo=read(f6/'datos/pronosticos_demostracion.csv');pred=read(f5/'predicciones/evaluacion_2025_y_contraste_2026.csv');scores=read(f5/'resultados/metricas_por_territorio.csv');comparisons=read(f5/'resultados/comparacion_con_referencia.csv')
 territories=[]
 for model in meta['modelos']:
  sid=model['id_serie'];level=model['nivel'];hist=[r for r in history if (r['nivel'],r['id_serie'])==(level,sid)]
  points=[]
  for r in demo:
   if (r['nivel'],r['id_serie'])==(level,sid):points.append(dict(mes=r['fecha_mes'][:7],origen=r['origen'],horizonte=int(r['horizonte']),pronostico=float(r['pronostico']),inferior=float(r['limite_inferior_95']),superior=float(r['limite_superior_95']),referencia=float(r['referencia']),real=None,modelo=r['candidato_aplicado']))
  windows={}
  for code,key in [('T2025_S1','prueba'),('T2025_S2','prueba'),('C2026_PARCIAL','contraste')]:
   for r in [x for x in pred if (x['nivel'],x['id_serie'],x['estrategia'],x['ventana'])==(level,sid,'seleccion',code)]:
    ref=next(x for x in pred if (x['nivel'],x['id_serie'],x['estrategia'],x['ventana'],x['fecha_mes'])==(level,sid,'referencia',code,r['fecha_mes']))
    windows.setdefault(key,[]).append(dict(mes=r['fecha_mes'][:7],origen=r['origen'],horizonte=int(r['horizonte']),pronostico=float(r['pronostico']),inferior=float(r['limite_inferior_95']),superior=float(r['limite_superior_95']),referencia=float(ref['pronostico']),real=int(r['real']),modelo=r['candidato_aplicado']))
  metrics={}
  for period,key in [('PRUEBA_2025','prueba'),('CONTRASTE_2026','contraste')]:
   metric=next(r for r in scores if (r['nivel'],r['id_serie'],r['estrategia'],r['periodo'])==(level,sid,'seleccion',period));ref=next(r for r in scores if (r['nivel'],r['id_serie'],r['estrategia'],r['periodo'])==(level,sid,'referencia',period));comparison=next(r for r in comparisons if (r['nivel'],r['id_serie'],r['periodo'])==(level,sid,period))
   metrics[key]={k:float(metric[k]) for k in ('mae','wape','cobertura_95','amplitud_media_95','sesgo_pct')};metrics[key].update(wape_referencia=float(ref['wape']),mae_referencia=float(ref['mae']),cobertura_referencia=float(ref['cobertura_95']),amplitud_referencia=float(ref['amplitud_media_95']),resultado=comparison['resultado'])
  territories.append(dict(id=sid,nombre=model['departamento'],nivel=level,modelo=model['candidato_aplicado'],modelo_fijo=model['candidato_fijo'],familia=model['familia'],respaldo=model['respaldo'],causa_respaldo=model['causa_respaldo'],historia=[[r['fecha_mes'][:7],int(r['nacidos_vivos'])] for r in hist],demo=points,prueba=windows['prueba'],contraste=windows['contraste'],metricas=metrics))
 payload=dict(meta=dict(titulo='Planificación materno-neonatal',corte=meta['corte'],origen=meta['origen'],inicio=meta['primer_mes'],fin=meta['ultimo_mes'],horizonte=meta['horizonte'],registros=sum(int(r['nacidos_vivos']) for r in history if r['nivel']=='nacional'),domicilio_desconocido=sum(int(r['nacidos_vivos'])*(1 if r['nivel']=='nacional' else -1) for r in history),autores=['Gersael Rojas Quijano','Mayerling Dayana Pancca Ccalla']),territorios=territories)
 (target/'datos.js').write_text('window.PROYECTO_DATA = '+json.dumps(payload,ensure_ascii=False,separators=(',',':'),allow_nan=False)+';\n',encoding='utf-8')
 (f6/'datos/datos_tablero.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
 for filename in ('index.html','estilos.css','app.js'):
  if target.resolve()!= (BASE/'tablero').resolve():shutil.copyfile(BASE/'tablero'/filename,target/filename)
 source=root/'Fase_01_Comprension_Negocio/recursos/logo_unam.jpg';shutil.copyfile(source,target/'assets/logo_unam.jpg')
 print('Tablero: 26 territorios; histórico, demostración y evaluación separados.')
if __name__=='__main__':main()
