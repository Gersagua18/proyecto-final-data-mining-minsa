"""Verifica predicciones, métricas y conservación de la selección de fase 4."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
import argparse,csv,gzip,hashlib,importlib.util,json,math,pickle,sys
from collections import Counter,defaultdict
BASE=Path(__file__).resolve().parent.parent

def read(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def close(a,b):return math.isclose(float(a),float(b),rel_tol=1e-9,abs_tol=1e-6)
def calc(rows):
 n=len(rows);total=math.fsum(float(r['real']) for r in rows);error=[float(r['pronostico'])-float(r['real']) for r in rows];sae=math.fsum(abs(x) for x in error);bias=math.fsum(error);width=math.fsum(float(r['limite_superior_95'])-float(r['limite_inferior_95']) for r in rows)
 return dict(n=n,volumen_real=total,mae=sae/n,wape=100*sae/total,sae=sae,sesgo_medio=bias/n,sesgo_pct=100*bias/total,cobertura_95=100*sum(float(r['limite_inferior_95'])<=float(r['real'])<=float(r['limite_superior_95']) for r in rows)/n,amplitud_media_95=width/n,amplitud_relativa_pct=100*width/total)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--fase3',type=Path,default=BASE.parent/'Fase_03_Preparacion_Datos');ap.add_argument('--fase4',type=Path,default=BASE.parent/'Fase_04_Modelado');args=ap.parse_args();f3=args.fase3;f4=args.fase4
 sys.path.insert(0,str(f4/'programacion'));import modelos_pronostico as api
 spec=importlib.util.spec_from_file_location('datos_temporales',f3/'programacion/datos_temporales.py');temporal=importlib.util.module_from_spec(spec);spec.loader.exec_module(temporal)
 pred=read(BASE/'predicciones/evaluacion_2025_y_contraste_2026.csv');logs=read(BASE/'resultados/ejecuciones_por_origen.csv');comparison=read(BASE/'resultados/comparacion_con_referencia.csv');criteria=read(BASE/'resultados/criterios_de_exito.csv');contract=json.loads((BASE/'configuracion/contrato_evaluacion.json').read_text(encoding='utf-8'));summary=json.loads((BASE/'resultados/resumen_evaluacion.json').read_text(encoding='utf-8'));frozen=json.loads((f4/'configuracion/seleccion_congelada.json').read_text(encoding='utf-8'));mapping={(s['nivel'],s['id_serie']):s for s in frozen['seleccion']};checks={}
 checks['884_filas_sin_duplicados']=len(pred)==884 and len({tuple(r[k] for k in ('ventana','nivel','id_serie','estrategia','fecha_mes')) for r in pred})==884
 checks['prueba_2025_300_territoriales_y_12_nacionales']=sum(r['uso']=='prueba' and r['estrategia']=='seleccion' and r['nivel']=='departamental' for r in pred)==300 and sum(r['uso']=='prueba' and r['estrategia']=='seleccion' and r['nivel']=='nacional' for r in pred)==12
 checks['contraste_2026_125_territoriales_y_5_nacionales']=sum(r['uso']=='contraste' and r['estrategia']=='seleccion' and r['nivel']=='departamental' for r in pred)==125 and sum(r['uso']=='contraste' and r['estrategia']=='seleccion' and r['nivel']=='nacional' for r in pred)==5
 checks['seleccion_fija_intacta']=summary['seleccion_sha256_antes']==summary['seleccion_sha256_despues']==sha(f4/'configuracion/seleccion_congelada.json') and all(r['candidato_fijo']==mapping[(r['nivel'],r['id_serie'])]['candidato'] for r in pred)
 checks['50_insumos_previos_conservados']=len(contract['insumos'])==50 and all(sha((f4 if r['fase']=='4' else f3)/r['archivo'])==r['sha256'] for r in contract['insumos'])
 checks['contrato_programa_y_protocolo_integros']=contract['programa_sha256']==sha(BASE/contract.get('archivo_codigo_ejecucion','programacion/evaluar.py')) and (not contract.get('revision_programacion') or contract['revision_programacion']['codigo_actual_sha256']==sha(BASE/'programacion/evaluar.py')) and contract['protocolo_sha256']==sha(BASE/'configuracion/protocolo_evaluacion.json')
 checks['lecturas_de_fase3_acotadas']=len(summary['lecturas_fase3'])==19 and not any('v2024' in p or 'demo2026' in p for p in summary['lecturas_fase3'])
 targets={};histories={};origins={'T2025_S1':('2024-12',120,6),'T2025_S2':('2025-06',126,6),'C2026_PARCIAL':('2025-12',132,5)}
 for code,(origin,n,h) in origins.items():
  for level in ('departamental','nacional'):
   folder=f3/'datos_preparados/ventanas'/code/level
   for r in read(folder/'objetivos.csv'):targets[(code,level,r['id_serie'],r['fecha_mes'])]=int(r['nacidos_vivos'])
   groups=defaultdict(list)
   for r in read(folder/'historia.csv'):groups[r['id_serie']].append(r)
   histories[(code,level)]=groups
 checks['objetivos_coinciden_con_fase3']=all(int(r['real'])==targets[(r['ventana'],r['nivel'],r['id_serie'],r['fecha_mes'])] for r in pred)
 checks['origen_horizonte_fechas_correctos']=all(r['origen']==origins[r['ventana']][0] and 1<=int(r['horizonte'])<=origins[r['ventana']][2] and r['fecha_mes']==api.avanzar(r['origen'],int(r['horizonte']))+'-01' for r in pred)
 checks['78_historias_con_corte_y_huella_correctos']=len(logs)==78 and all(int(r['n_historia'])==origins[r['ventana']][1] and r['sha256_historia']==api.huella_historia(histories[(r['ventana'],r['nivel'])][r['id_serie']]) and max(x['fecha_mes'][:7] for x in histories[(r['ventana'],r['nivel'])][r['id_serie']])==r['origen'] for r in logs)
 baseline=[]
 for r in [x for x in pred if x['estrategia']=='referencia']:
  history=histories[(r['ventana'],r['nivel'])][r['id_serie']];lookup={x['fecha_mes']:int(x['nacidos_vivos']) for x in history};date=str(int(r['fecha_mes'][:4])-1)+r['fecha_mes'][4:];baseline.append(float(r['pronostico'])==lookup[date] and date[:7]<=r['origen'])
 checks['referencia_desde_el_mismo_mes_previo']=all(baseline)
 old=read(f4/'predicciones/reservados_2025_S1_sin_objetivos.csv');oldmap={(r['nivel'],r['id_serie'],r['fecha_mes']):r for r in old}
 checks['156_pronosticos_e_intervalos_previos_inmutables']=all(close(r[k],oldmap[(r['nivel'],r['id_serie'],r['fecha_mes'])][k]) for r in pred if r['ventana']=='T2025_S1' and r['estrategia']=='seleccion' for k in ('pronostico','limite_inferior_95','limite_superior_95'))
 checks['puntos_intervalos_finitos_no_negativos']=all(math.isfinite(float(r[k])) for r in pred for k in ('pronostico','limite_inferior_95','limite_superior_95')) and all(0<=float(r['limite_inferior_95'])<=float(r['pronostico'])<=float(r['limite_superior_95']) for r in pred)
 checks['errores_y_cobertura_fila_correctos']=all(close(r['error'],float(r['pronostico'])-float(r['real'])) and close(r['error_absoluto'],abs(float(r['pronostico'])-float(r['real']))) and (r['dentro_intervalo_95']=='True')==(float(r['limite_inferior_95'])<=float(r['real'])<=float(r['limite_superior_95'])) for r in pred)
 def subset(row):
  return [r for r in pred if r['estrategia']==row['estrategia'] and r['nivel']==row['nivel'] and (r['uso']=='prueba' if row['periodo']=='PRUEBA_2025' else r['uso']=='contraste' if row['periodo']=='CONTRASTE_2026' else r['ventana']==row['periodo'])]
 for name,extra in [('metricas_por_periodo',()),('metricas_por_territorio',('id_serie',)),('metricas_por_horizonte',('horizonte',))]:
  ok=[]
  for row in read(BASE/'resultados'/(name+'.csv')):
   rows=[r for r in subset(row) if all(r[k]==row[k] for k in extra)];ok.append(all(close(row[k],v) for k,v in calc(rows).items()))
  checks[name+'_recalculadas_sin_api']=all(ok)
 ctest=[r for r in comparison if r['periodo']=='PRUEBA_2025' and r['nivel']=='departamental']
 checks['17_mejoras_6_empeoran_2_iguales']=Counter(r['resultado'] for r in ctest)==Counter(mejora=17,empeora=6,iguala=2)
 checks['comparaciones_con_referencia_correctas']=all(close(r['mejora_wape_puntos'],float(r['wape_referencia'])-float(r['wape_seleccion'])) and r['resultado']==('mejora' if float(r['mejora_wape_puntos'])>1e-9 else 'empeora' if float(r['mejora_wape_puntos'])< -1e-9 else 'iguala') for r in comparison)
 fallbacks=[r for r in logs if r['respaldo']=='True']
 checks['un_respaldo_ucayali_contraste_explicito']=len(fallbacks)==1 and fallbacks[0]['departamento']=='Ucayali' and fallbacks[0]['ventana']=='C2026_PARCIAL' and fallbacks[0]['candidato_fijo']=='SARIMA_03' and fallbacks[0]['candidato_aplicado']=='REF_12' and bool(fallbacks[0]['causa_respaldo'])
 checks['configuracion_solo_fija_o_respaldo']=all(r['candidato_aplicado']==r['candidato_fijo'] or (r['respaldo']=='True' and r['candidato_aplicado']=='REF_12') for r in logs)
 # Reproducción completa de los puntos y bandas de la selección, sin pasar objetivos a la API.
 reproduced=[];fallback_reproduced=[]
 for log in logs:
  s=mapping[(log['nivel'],log['id_serie'])];config=json.loads(s['configuracion_json']);history=histories[(log['ventana'],log['nivel'])][log['id_serie']]
  if log['ventana']=='T2025_S1':
   with gzip.open(f4/s['archivo_modelo'],'rb') as f:bundle=pickle.load(f)
  else:
   try:
    bundle=api.ajustar(history,config,log['origen']);api.pronosticar(bundle,origins[log['ventana']][2],semilla=int(log['semilla']),repeticiones=2000);failed=False
   except api.AjusteRechazado:
    failed=True;bundle=api.ajustar(history,{'id':'REF_12','familia':'REFERENCIA','descripcion':'Mismo mes del año anterior'},log['origen'])
   fallback_reproduced.append(failed==(log['respaldo']=='True'))
  fc=api.pronosticar(bundle,origins[log['ventana']][2],semilla=int(log['semilla']),repeticiones=2000)
  rows=sorted([r for r in pred if r['estrategia']=='seleccion' and (r['ventana'],r['nivel'],r['id_serie'])==(log['ventana'],log['nivel'],log['id_serie'])],key=lambda r:int(r['horizonte']))
  reproduced.append(all(close(r[k],fc[kk][i]) for i,r in enumerate(rows) for k,kk in [('pronostico','pronostico'),('limite_inferior_95','limite_inferior'),('limite_superior_95','limite_superior')]))
 checks['442_pronosticos_y_bandas_reproducidos']=all(reproduced);checks['fallo_y_respaldo_reproducidos']=all(fallback_reproduced)
 selectedtest=[r for r in pred if r['uso']=='prueba' and r['nivel']=='departamental' and r['estrategia']=='seleccion'];reftest=[r for r in pred if r['uso']=='prueba' and r['nivel']=='departamental' and r['estrategia']=='referencia']
 checks['criterio_principal_sin_2026']=summary['criterio_precision_cumplido']==(calc(selectedtest)['wape']<calc(reftest)['wape']) and calc(selectedtest)['volumen_real']==375921
 from revisar_criterios import entrega_completa
 estado_entrega='Cumplido en fase 6' if entrega_completa(BASE) else 'Pendiente de fase 6'
 checks['criterios_originales_y_estado_entrega_coherente']=len(criteria)==4 and next(r for r in criteria if r['codigo']=='C2')['estado']=='Cumplido' and next(r for r in criteria if r['codigo']=='C4')['estado']==estado_entrega
 checks['seis_iteraciones_sin_retocar_seleccion']=len(read(BASE/'resultados/proximas_iteraciones.csv'))==6 and summary['busqueda_nueva']==False
 outside={(r['departamento'],r['fecha_mes']) for r in selectedtest if r['dentro_intervalo_95']=='False'}
 checks['cuatro_casos_fuera_de_banda_identificados']=outside=={('Áncash','2025-01-01'),('Ica','2025-01-01'),('Ica','2025-03-01'),('Tacna','2025-01-01')}
 result=dict(fecha='2026-11-30',fecha_revision=datetime.now(timezone(timedelta(hours=-5))).date().isoformat(),correcto=all(checks.values()),controles=len(checks),comprobaciones=checks)
 (BASE/'resultados/verificacion_evaluacion.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2));assert result['correcto']
if __name__=='__main__':main()
