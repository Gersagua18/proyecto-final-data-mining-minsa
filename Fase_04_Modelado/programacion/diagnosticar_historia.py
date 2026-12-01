"""Diagnóstico previo: ADF, ACF y PACF exclusivamente con enero 2015-diciembre 2023."""
from pathlib import Path
import os
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[var]='1'
import argparse,csv
from collections import defaultdict
import numpy as np
from statsmodels.tsa.stattools import adfuller,acf,pacf
BASE=Path(__file__).resolve().parent.parent

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--fase3',type=Path,default=BASE.parent/'Fase_03_Preparacion_Datos');args=ap.parse_args()
 summary=[];correlations=[]
 for nivel in ('departamental','nacional'):
  path=args.fase3/'datos_preparados/ventanas/V2024_S1'/nivel/'historia.csv'
  with path.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
  series=defaultdict(list)
  for r in rows:
   if r['fecha_mes'][:7]>'2023-12':raise ValueError('Historia fuera del entrenamiento inicial.')
   series[r['id_serie']].append(r)
  for sid,data in series.items():
   y=np.array([int(r['nacidos_vivos']) for r in data],dtype=float)
   for label,z in [('original',y),('d1',np.diff(y)),('D1_12',y[12:]-y[:-12]),('d1_D1_12',np.diff(y[12:]-y[:-12]))]:
    result=adfuller(z,maxlag=12,regression='c',autolag='AIC');a=acf(z,nlags=24,fft=False);p=pacf(z,nlags=24,method='ywm')
    common=dict(nivel=nivel,id_serie=sid,departamento=data[0]['departamento'],transformacion=label)
    summary.append(dict(**common,n=len(z),adf_estadistico=float(result[0]),adf_p=float(result[1]),adf_rezagos=int(result[2]),adf_nobs=int(result[3]),adf_critico_5=float(result[4]['5%']),acf_1=float(a[1]),acf_12=float(a[12]),pacf_1=float(p[1]),pacf_12=float(p[12])))
    for lag in range(1,25):correlations.append(dict(**common,rezago=lag,acf=float(a[lag]),pacf=float(p[lag])))
 for name,data in [('diagnostico_historia_2015_2023',summary),('correlaciones_historia_2015_2023',correlations)]:
  with (BASE/'resultados'/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
 print('Diagnóstico: '+str(len(summary))+' series-transformación; '+str(len(correlations))+' rezagos.',flush=True)
if __name__=='__main__':main()
