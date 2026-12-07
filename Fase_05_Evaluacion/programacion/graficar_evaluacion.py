"""Figuras de prueba y contraste de los pronósticos de nacidos vivos registrados."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np
BASE=Path(__file__).resolve().parent.parent
BLUE='#145B75';ORANGE='#B96324';BLACK='#232D32'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','figure.facecolor':'white'})
def read(n):
 with (BASE/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(fig,name):fig.savefig(BASE/'graficos'/name,dpi=180,bbox_inches='tight');plt.close(fig)
def num(x,pos):return format(int(x),',').replace(',',' ')
def line_panel(ax,rows,sid,name,labels):
 data=sorted([r for r in rows if r['id_serie']==sid and r['estrategia']=='seleccion'],key=lambda r:r['fecha_mes']);ref=sorted([r for r in rows if r['id_serie']==sid and r['estrategia']=='referencia'],key=lambda r:r['fecha_mes']);x=np.arange(len(data))
 ax.fill_between(x,[float(r['limite_inferior_95']) for r in data],[float(r['limite_superior_95']) for r in data],color=BLUE,alpha=.15,label='Intervalo nominal 95 %')
 for key,color,label,style in [('real',BLACK,'Observado','-'),('pronostico',BLUE,'Selección fija','-')]:ax.plot(x,[float(r[key]) for r in data],color=color,marker='o',ms=3,label=label,ls=style)
 ax.plot(x,[float(r['pronostico']) for r in ref],color=ORANGE,ls='--',label='Referencia anual');ax.set_title(name,loc='left',fontsize=11);ax.set_ylabel('Nacidos vivos');ax.yaxis.set_major_formatter(FuncFormatter(num));ax.grid(axis='y',alpha=.2);ax.set_xticks(x,labels)
 return data

def main():
 data=[r for r in read('resultados/comparacion_con_referencia.csv') if r['periodo']=='PRUEBA_2025' and r['nivel']=='departamental'];data.sort(key=lambda r:float(r['wape_referencia']))
 fig,ax=plt.subplots(figsize=(10,8));y=np.arange(len(data))
 for i,r in enumerate(data):ax.plot([float(r['wape_referencia']),float(r['wape_seleccion'])],[i,i],color='#C7D1D5',lw=2)
 ax.scatter([float(r['wape_referencia']) for r in data],y,color=ORANGE,label='Referencia anual',s=35,zorder=3);ax.scatter([float(r['wape_seleccion']) for r in data],y,color=BLUE,label='Selección de fase 4',s=35,zorder=4)
 ax.set_yticks(y,[r['departamento'] for r in data]);ax.set_xlabel('WAPE de prueba 2025 (%) · menor es mejor');ax.set_title('Resultado de prueba por departamento y Callao');ax.grid(axis='x',alpha=.2);ax.legend(loc='lower right');fig.tight_layout();save(fig,'01_wape_prueba_por_territorio.png')
 pred=read('predicciones/evaluacion_2025_y_contraste_2026.csv');test=[r for r in pred if r['uso']=='prueba'];contrast=[r for r in pred if r['uso']=='contraste']
 fig,axs=plt.subplots(2,1,figsize=(10,7),sharex=True)
 for ax,sid,name in zip(axs,['PE','18'],['Perú · ETS(M,A,M)','Moquegua · SARIMA(1,1,0)(0,1,1)₁₂']):
  line_panel(ax,test,sid,name,['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic']);ax.axvline(5.5,color='#727B80',ls=':',lw=1)
 axs[0].legend(ncol=2,fontsize=8,loc='lower left');axs[-1].set_xlabel('Prueba 2025 · dos pronósticos de seis meses');fig.tight_layout();save(fig,'02_prueba_nacional_moquegua.png')
 data=read('resultados/metricas_por_horizonte.csv');fig,axs=plt.subplots(1,2,figsize=(10,3.8))
 for ax,nivel,name in zip(axs,['departamental','nacional'],['25 ámbitos territoriales','Nacional independiente']):
  for strategy,color,label in [('referencia',ORANGE,'Referencia anual'),('seleccion',BLUE,'Selección fija')]:
   rows=[r for r in data if r['periodo']=='PRUEBA_2025' and r['nivel']==nivel and r['estrategia']==strategy];ax.plot([int(r['horizonte']) for r in rows],[float(r['wape']) for r in rows],color=color,marker='o',label=label)
  ax.set_title(name,fontsize=11);ax.set_xlabel('Mes del horizonte');ax.set_ylabel('WAPE de prueba 2025 (%)');ax.set_xticks(range(1,7));ax.grid(alpha=.2);ax.legend(fontsize=8)
 fig.tight_layout();save(fig,'03_error_por_horizonte_2025.png')
 fig,ax=plt.subplots(figsize=(10,4.5));line_panel(ax,contrast,'PE','Perú · contraste parcial enero–mayo 2026',['Ene','Feb','Mar','Abr','May']);ax.legend(ncol=2,fontsize=8,loc='lower left');ax.set_xlabel('Pronóstico de cinco meses desde diciembre 2025');fig.tight_layout();save(fig,'04_contraste_nacional_2026.png')
 print('Cuatro figuras de evaluación generadas.')
if __name__=='__main__':main()
