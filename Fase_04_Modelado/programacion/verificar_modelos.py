"""Contrastes técnicos independientes de métricas, selección, artefactos y tiempo."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import os
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[var]='1'
import argparse,csv,gzip,hashlib,json,math,pickle
from collections import defaultdict
import numpy as np
from scipy.stats import chi2
import modelos_pronostico as api
BASE=Path(__file__).resolve().parent.parent

def leer(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def close(a,b):return math.isclose(float(a),float(b),rel_tol=1e-9,abs_tol=1e-7)
def m(rows):
 err=sum(abs(float(r['real'])-float(r['pronostico'])) for r in rows);s=sum(float(r['real']) for r in rows)
 return dict(mae=err/len(rows),wape=100*err/s,sae=err,suma_real=s,n=len(rows),cobertura_95=100*sum(float(r['limite_inferior_95'])<=float(r['real'])<=float(r['limite_superior_95']) for r in rows)/len(rows),amplitud_media_95=sum(float(r['limite_superior_95'])-float(r['limite_inferior_95']) for r in rows)/len(rows))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--fase3',type=Path,default=BASE.parent/'Fase_03_Preparacion_Datos');args=ap.parse_args();f3=args.fase3
 c={};summary=json.loads((BASE/'resultados/resumen_modelado.json').read_text(encoding='utf-8'));p=json.loads((BASE/'configuracion/protocolo_modelado.json').read_text(encoding='utf-8'))
 selection=leer(BASE/'resultados/seleccion_por_serie.csv');scores=leer(BASE/'resultados/comparacion_candidatos_2024.csv');logs=leer(BASE/'resultados/ajustes_validacion.csv');pred=leer(BASE/'predicciones/validacion_todos_candidatos.csv');chosen=leer(BASE/'predicciones/validacion_seleccionados.csv');reference=leer(BASE/'predicciones/validacion_referencia.csv');reserved=leer(BASE/'predicciones/reservados_2025_S1_sin_objetivos.csv')
 c['26_series_y_15_opciones']=len(selection)==26 and len(scores)==390 and len(logs)==780 and len({(r['nivel'],r['id_serie']) for r in selection})==26
 c['312_observaciones_seleccionadas']=len(chosen)==len(reference)==312 and sum(r['nivel']=='departamental' for r in chosen)==300
 c['156_pronosticos_sin_objetivos']=len(reserved)==156 and all('real' not in r and 'nacidos_vivos' not in r for r in reserved)
 c['lecturas_solo_validacion']=len(summary['lecturas_fase3'])==13 and all('v2024_s' in n or n.endswith('protocolo_temporal.json') for n in summary['lecturas_fase3'])
 c['pronosticos_solo_seis_meses']=all(1<=int(r['horizonte'])<=6 for r in chosen+reference+reserved)
 contract=json.loads((BASE/'configuracion/contrato_ejecucion.json').read_text(encoding='utf-8'))
 c['12_insumos_con_huella_verificada']=len(contract['insumos'])==12 and all(hashlib.sha256((f3/r['archivo']).read_bytes()).hexdigest()==r['sha256'] for r in contract['insumos'])
 hashes=[hashlib.sha256((BASE/name).read_bytes()).hexdigest() for name in ('programacion/modelar.py','programacion/modelos_pronostico.py')]
 signature=hashlib.sha256(json.dumps(dict(protocolo=contract['protocolo_sha256'],insumos=contract['insumos'],codigo=hashes),sort_keys=True).encode()).hexdigest()
 c['firma_del_experimento_integra']=signature==summary['firma']==contract['firma'] and contract['protocolo_sha256']==hashlib.sha256((BASE/'configuracion/protocolo_modelado.json').read_bytes()).hexdigest()
 calcs=[]
 for row in leer(BASE/'resultados/metricas_validacion.csv'):
  data=chosen if row['estrategia']=='seleccion' else reference
  data=[r for r in data if r['nivel']==row['nivel'] and (row['ventana']=='CONJUNTO' or r['ventana']==row['ventana'])]
  calcs.append(all(close(row[k],v) for k,v in m(data).items()))
 c['metricas_y_cobertura_recalculadas_sin_api']=all(calcs)
 horizons=[]
 for row in leer(BASE/'resultados/metricas_horizonte.csv'):
  data=chosen if row['estrategia']=='seleccion' else reference;data=[r for r in data if r['nivel']==row['nivel'] and r['horizonte']==row['horizonte']]
  horizons.append(all(close(row[k],v) for k,v in m(data).items()))
 c['metricas_seis_horizontes_recalculadas']=all(horizons)
 predgroups=defaultdict(list)
 for r in pred:predgroups[(r['nivel'],r['id_serie'],r['candidato'])].append(r)
 matches=[];eligible=[];rules=[]
 for r in scores:
  rows=predgroups[(r['nivel'],r['id_serie'],r['candidato'])];fits=[l for l in logs if (l['nivel'],l['id_serie'],l['candidato'])==(r['nivel'],r['id_serie'],r['candidato'])]
  expected=len(rows)==12 and all(l['estado']=='correcto' and l['convergio']=='True' for l in fits)
  eligible.append((r['elegible']=='True')==expected)
  if expected:
   err=sum(abs(float(x['real'])-float(x['pronostico'])) for x in rows);s=sum(float(x['real']) for x in rows)
   matches.append(close(err/s*100,r['wape']) and close(err/12,r['mae']))
 for s in selection:
  options=[r for r in scores if (r['nivel'],r['id_serie'])==(s['nivel'],s['id_serie']) and r['elegible']=='True'];ref=next(r for r in options if r['candidato']=='REF_12');opts=[r for r in options if r['candidato']!='REF_12' and float(r['wape'])<float(ref['wape'])-1e-9]
  win=min(opts,key=lambda r:(float(r['wape']),float(r['mae']),int(r['complejidad']),r['candidato'])) if opts else ref
  rules.append(win['candidato']==s['ganador_validacion'] and (s['candidato']==s['ganador_validacion'] or (s['candidato']=='REF_12' and bool(s['fallback_refit']))))
 c['elegibilidad_reconstruida']=all(eligible);c['390_comparaciones_recalculadas']=all(matches);c['seleccion_y_respaldo_segun_protocolo']=all(rules)
 c['cuatro_ajustes_no_elegibles_documentados']=sum(l['estado']!='correcto' for l in logs)==4
 c['un_respaldo_cusco_documentado']=sum(bool(r['fallback_refit']) for r in selection)==1 and next(r for r in selection if r['departamento']=='Cusco')['candidato']=='REF_12'
 c['intervalos_y_puntos_validos']=all(math.isfinite(float(r[k])) for r in chosen+reference+reserved for k in ('pronostico','limite_inferior_95','limite_superior_95')) and all(0<=float(r['limite_inferior_95'])<=float(r['pronostico'])<=float(r['limite_superior_95']) for r in chosen+reference+reserved)
 c['sin_pronosticos_crudos_negativos']=all(float(r['pronostico_sin_restriccion'])>=0 for r in pred)
 # Cotejo de objetivos 2024 y referencia contra la historia de su propio origen.
 sources={};targetmap={}
 for nivel in ('departamental','nacional'):
  for window in ('V2024_S1','V2024_S2'):
   folder=f3/'datos_preparados/ventanas'/window/nivel
   sources[(nivel,window)]={(r['id_serie'],r['fecha_mes']):int(r['nacidos_vivos']) for r in leer(folder/'historia.csv')}
   for r in leer(folder/'objetivos.csv'):targetmap[(nivel,window,r['id_serie'],r['fecha_mes'])]=int(r['nacidos_vivos'])
 c['objetivos_2024_correctos']=all(int(r['real'])==targetmap[(r['nivel'],r['ventana'],r['id_serie'],r['fecha_mes'])] for r in pred)
 c['referencia_igual_mes_del_anio_previo']=all(float(r['pronostico'])==sources[(r['nivel'],r['ventana'])][(r['id_serie'],str(int(r['fecha_mes'][:4])-1)+r['fecha_mes'][4:])] for r in reference)
 reprod=[];history_checks=[];params_checks=[];lbchecks=[]
 diagnostics={(r['nivel'],r['id_serie']):r for r in leer(BASE/'resultados/diagnosticos_residuos.csv')}
 params=leer(BASE/'resultados/parametros_modelos_refit.csv')
 for s in selection:
  file=BASE/s['archivo_modelo'];assert hashlib.sha256(file.read_bytes()).hexdigest()==s['sha256_modelo']
  with gzip.open(file,'rb') as f:bundle=pickle.load(f)
  history_checks.append(len(bundle['historia'])==120 and bundle['periodos'][0]=='2015-01' and bundle['periodos'][-1]==bundle['origen']=='2024-12' and all(x<='2024-12' for x in bundle['periodos']))
  fc=api.pronosticar(bundle,6,semilla=next(int(r['semilla']) for r in reserved if (r['nivel'],r['id_serie'])==(s['nivel'],s['id_serie'])),repeticiones=2000)
  rr=[r for r in reserved if (r['nivel'],r['id_serie'])==(s['nivel'],s['id_serie'])]
  reprod.append(all(close(r[k],fc[kk][i]) for i,r in enumerate(rr) for k,kk in [('pronostico','pronostico'),('limite_inferior_95','limite_inferior'),('limite_superior_95','limite_superior')]))
  config=bundle['configuracion'];fit=bundle['ajuste'];y=np.asarray(bundle['historia'])
  actual=[] if fit is None else list(map(float,np.asarray(fit.params)))
  listed=[float(r['valor']) for r in params if (r['nivel'],r['id_serie'])==(s['nivel'],s['id_serie'])]
  params_checks.append(len(actual)==len(listed) and all(close(a,b) for a,b in zip(actual,listed)))
  if fit is None:res=y[12:]-y[:-12];df=0
  else:
   res=np.asarray(fit.resid)*bundle['escala_entrenamiento'] if config['familia']=='SARIMA' else y-np.asarray(fit.fittedvalues)*bundle['escala_entrenamiento'];res=res[max(12,int(getattr(fit,'loglikelihood_burn',0))):]
   df=(config['order'][0]+config['order'][2]+config['seasonal_order'][0]+config['seasonal_order'][2]) if config['familia']=='SARIMA' else 0
  v=list(map(float,res));mean=sum(v)/len(v);v=[z-mean for z in v];den=sum(z*z for z in v);n=len(v)
  for lag in (12,24):
   Q=n*(n+2)*sum((sum(v[t]*v[t-j] for t in range(j,n))/den)**2/(n-j) for j in range(1,lag+1));pv=float(chi2.sf(Q,lag-df));lbchecks.append(close(pv,diagnostics[(s['nivel'],s['id_serie'])]['ljungbox_p_'+str(lag)]))
 c['26_artefactos_con_huella_y_origen_correctos']=all(history_checks)
 c['156_pronosticos_e_intervalos_reproducidos']=all(reprod)
 c['parametros_coinciden_con_modelos']=all(params_checks)
 c['ljungbox_contrastado_con_formula_independiente']=all(lbchecks)
 c['104_diagnosticos_previos_y_2496_correlaciones']=len(leer(BASE/'resultados/diagnostico_historia_2015_2023.csv'))==104 and len(leer(BASE/'resultados/correlaciones_historia_2015_2023.csv'))==2496
 frozen=json.loads((BASE/'configuracion/seleccion_congelada.json').read_text(encoding='utf-8'))
 c['seleccion_congelada_coincide']=len(frozen['seleccion'])==26 and all(next(x for x in frozen['seleccion'] if (x['nivel'],x['id_serie'])==(r['nivel'],r['id_serie']))['candidato']==r['candidato'] for r in selection)
 def rejects(rows):
  try:api.validar_historia(rows,'2023-12')
  except ValueError:return True
  return False
 sample=leer(f3/'datos_preparados/ventanas/V2024_S1/nacional/historia.csv')
 def changed(index,**values):
  rows=[dict(r) for r in sample];rows[index].update(values);return rows
 c['rechaza_historia_futura']=rejects(changed(-1,fecha_mes='2024-01-01'))
 c['rechaza_meses_ausentes']=rejects(sample[:50]+sample[51:])
 c['rechaza_duplicados']=rejects(sample+[dict(sample[-1])])
 c['rechaza_conteos_negativos_o_no_finitos']=rejects(changed(0,nacidos_vivos=-1)) and rejects(changed(0,nacidos_vivos=float('nan')))
 c['identificadores_conservan_ceros']=next(r for r in selection if r['departamento']=='Amazonas')['id_serie']=='01'
 result=dict(fecha='2026-11-30',fecha_revision=datetime.now(timezone(timedelta(hours=-5))).date().isoformat(),correcto=all(c.values()),controles=len(c),comprobaciones=c)
 (BASE/'resultados/verificacion_tecnica.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)
 assert result['correcto']
if __name__=='__main__':main()
