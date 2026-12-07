"""Gráficos de validación y diagnóstico de los modelos seleccionados."""
from pathlib import Path
import os
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[var]='1'
import csv,gzip,pickle
from collections import defaultdict
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from statsmodels.tsa.stattools import acf
import modelos_pronostico as api
BASE=Path(__file__).resolve().parent.parent
BLUE='#145B75';ORANGE='#B96324';GRAY='#717B82'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','figure.facecolor':'white'})
def leer(name):
 with (BASE/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def guardar(fig,name):
 fig.savefig(BASE/'graficos'/name,dpi=180,bbox_inches='tight');plt.close(fig)
def miles(x,pos):return format(int(x),',').replace(',',' ')
def main():
 selections=leer('resultados/seleccion_por_serie.csv')
 data=[r for r in selections if r['nivel']=='departamental'];data.sort(key=lambda r:float(r['wape_referencia']))
 fig,ax=plt.subplots(figsize=(10,8));y=np.arange(len(data))
 for i,r in enumerate(data):ax.plot([float(r['wape_validacion']),float(r['wape_referencia'])],[i,i],color='#C7D1D5',lw=2)
 ax.scatter([float(r['wape_referencia']) for r in data],y,color=ORANGE,label='Referencia anual',s=35,zorder=3)
 ax.scatter([float(r['wape_validacion']) for r in data],y,color=BLUE,label='Selección conservada',s=35,zorder=4)
 ax.set_yticks(y,[r['departamento'] for r in data]);ax.set_xlabel('WAPE de validación 2024 (%) · menor es mejor');ax.grid(axis='x',alpha=.2);ax.legend(loc='lower right');ax.set_title('Precisión por departamento y Callao');fig.tight_layout();guardar(fig,'01_wape_por_territorio.png')
 selected=leer('predicciones/validacion_seleccionados.csv');reference=leer('predicciones/validacion_referencia.csv')
 fig,axs=plt.subplots(2,1,figsize=(10,7),sharex=True)
 for ax,(sid,name) in zip(axs,[('PE','Perú · ETS(M,A,M)'),('18','Moquegua · SARIMA(1,1,0)(0,1,1)₁₂')]):
  ss=sorted([r for r in selected if r['id_serie']==sid],key=lambda r:r['fecha_mes']);rr=sorted([r for r in reference if r['id_serie']==sid],key=lambda r:r['fecha_mes']);x=np.arange(12)
  ax.fill_between(x,[float(r['limite_inferior_95']) for r in ss],[float(r['limite_superior_95']) for r in ss],color=BLUE,alpha=.15,label='Intervalo nominal 95 %')
  ax.plot(x,[float(r['real']) for r in ss],color='#1D2428',marker='o',ms=3,label='Observado')
  ax.plot(x,[float(r['pronostico']) for r in ss],color=BLUE,marker='o',ms=3,label='Selección')
  ax.plot(x,[float(r['pronostico']) for r in rr],color=ORANGE,ls='--',label='Referencia')
  ax.axvline(5.5,color=GRAY,ls=':',lw=1);ax.set_title(name,loc='left',fontsize=11);ax.set_ylabel('Nacidos vivos');ax.yaxis.set_major_formatter(FuncFormatter(miles));ax.grid(axis='y',alpha=.2)
 axs[0].legend(ncol=2,fontsize=8,loc='lower left');axs[-1].set_xticks(np.arange(12),['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic']);axs[-1].set_xlabel('2024 · dos pronósticos de seis meses, con actualización al origen de julio')
 fig.tight_layout();guardar(fig,'02_validacion_nacional_moquegua.png')
 data=leer('resultados/metricas_horizonte.csv');fig,axs=plt.subplots(1,2,figsize=(10,3.8))
 for ax,nivel,name in zip(axs,['departamental','nacional'],['25 ámbitos territoriales','Nacional independiente']):
  for estrategia,color,label in [('referencia',ORANGE,'Referencia anual'),('seleccion',BLUE,'Selección')]:
   rr=[r for r in data if r['nivel']==nivel and r['estrategia']==estrategia];ax.plot([int(r['horizonte']) for r in rr],[float(r['wape']) for r in rr],marker='o',color=color,label=label)
  ax.set_title(name,fontsize=11);ax.set_xlabel('Mes del horizonte');ax.set_ylabel('WAPE 2024 (%)');ax.set_xticks(range(1,7));ax.grid(alpha=.2);ax.legend(fontsize=8)
 fig.tight_layout();guardar(fig,'03_error_por_horizonte.png')
 fig,axs=plt.subplots(2,2,figsize=(10,6.8))
 for i,(nivel,sid,name) in enumerate([('nacional','PE','Perú'),('departamental','18','Moquegua')]):
  with gzip.open(BASE/'modelos'/(nivel+'_'+sid+'.pkl.gz'),'rb') as f:bundle=pickle.load(f)
  fit=bundle['ajuste'];y=np.asarray(bundle['historia']);res=np.asarray(fit.resid)*bundle['escala_entrenamiento'] if bundle['configuracion']['familia']=='SARIMA' else y-np.asarray(fit.fittedvalues)*bundle['escala_entrenamiento'];burn=max(12,int(getattr(fit,'loglikelihood_burn',0)));res=res[burn:]
  axs[i,0].plot(np.arange(len(res)),res,lw=1,color=BLUE);axs[i,0].axhline(0,color=GRAY,lw=1);axs[i,0].set_title(name+' · residuos del ajuste hasta 2024',fontsize=10);axs[i,0].set_xlabel('Meses tras excluir inicio');axs[i,0].set_ylabel('Error en nacimientos')
  a=acf(res,nlags=24,fft=False);axs[i,1].vlines(range(1,25),0,a[1:],color=BLUE);axs[i,1].axhline(0,color=GRAY,lw=1)
  band=1.96/np.sqrt(len(res));axs[i,1].axhspan(-band,band,color=GRAY,alpha=.15);axs[i,1].set_title(name+' · ACF de residuos',fontsize=10);axs[i,1].set_xlabel('Rezago mensual');axs[i,1].set_ylabel('Autocorrelación');axs[i,1].set_ylim(-1,1)
 fig.tight_layout();guardar(fig,'04_residuos_y_acf.png')
 print('Cuatro gráficos de modelado generados.')
if __name__=='__main__':main()
