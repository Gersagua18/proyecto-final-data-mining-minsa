"""Gráficos descriptivos del perfil del CNV; no entrena modelos."""
from pathlib import Path
from datetime import datetime
import argparse,json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter

BASE=Path(__file__).resolve().parent.parent
BLUE="#23657B";LIGHT="#8CB6C2";ORANGE="#BD7842";GRID="#DDE3E6"
def miles(x,pos=None):return f"{int(x):,}".replace(","," ")
def style(ax):
 ax.spines[["top","right"]].set_visible(False)
 ax.grid(axis="y",color=GRID,lw=.6);ax.set_axisbelow(True)
def guardar(fig,out,name):
 fig.savefig(out/name,dpi=180,bbox_inches="tight",facecolor="white")
 plt.close(fig)
def main(base):
 d=json.loads((base/"perfil_datos.json").read_text(encoding="utf-8"));out=base/"graficos";out.mkdir(exist_ok=True)
 plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.titlesize":12})
 train=[r for r in d["mensual"] if r["periodo"]<="2023-12"]
 x=[datetime.strptime(r["periodo"],"%Y-%m") for r in train];y=[r["registros"] for r in train]
 fig,ax=plt.subplots(figsize=(9,3.7))
 ax.plot(x,y,color=BLUE,lw=1.6)
 ax.set(title="Nacidos vivos registrados por mes, 2015–2023",ylabel="Registros",xlabel="Mes de nacimiento")
 ax.set_xlim(x[0],x[-1]);ax.xaxis.set_major_locator(mdates.YearLocator());ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"));ax.yaxis.set_major_formatter(FuncFormatter(miles));style(ax)
 guardar(fig,out,"01_evolucion_mensual.png")
 s=d["perfil_mensual"];m=[r["mes"] for r in s]
 fig,ax=plt.subplots(figsize=(9,3.7))
 ax.fill_between(m,[r["q1"] for r in s],[r["q3"] for r in s],color=LIGHT,alpha=.45,label="Cuartiles 25–75 %")
 ax.plot(m,[r["media_indice"] for r in s],"-o",color=BLUE,label="Índice medio")
 ax.axhline(100,color="#777777",ls="--",lw=.9)
 ax.set_xticks(m,["Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic"])
 ax.set(title="Perfil mensual relativo, 2015–2023",ylabel="Índice: promedio mensual del año = 100",xlabel="Mes")
 style(ax);ax.legend(loc="best",frameon=False,fontsize=8)
 guardar(fig,out,"02_perfil_mensual.png")
 ds=sorted(d["departamentos"],key=lambda r:r["registros_entrenamiento"])
 fig,ax=plt.subplots(figsize=(9,6.2))
 ax.barh([r["departamento"] for r in ds],[r["participacion_entrenamiento_pct"] for r in ds],color=BLUE,height=.75)
 ax.grid(axis="x",color=GRID,lw=.6);ax.set_axisbelow(True);ax.spines[["top","right"]].set_visible(False)
 ax.set(title="Distribución territorial de los registros identificados, 2015–2023",xlabel="Participación en el total con domicilio identificado (%)")
 for i,r in enumerate(ds):ax.text(r["participacion_entrenamiento_pct"]+.2,i,f'{r["participacion_entrenamiento_pct"]:.2f} %',va="center",fontsize=8)
 ax.set_xlim(0,max(r["participacion_entrenamiento_pct"] for r in ds)+4)
 guardar(fig,out,"03_distribucion_territorial.png")
 quality=sorted([r for r in d["calidad"] if r["sin_informacion"]>0],key=lambda r:r["porcentaje_sin_informacion"])
 fig,ax=plt.subplots(figsize=(9,5))
 ax.barh([r["variable"] for r in quality],[r["porcentaje_sin_informacion"] for r in quality],color=ORANGE)
 ax.set(title="Valores sin información por variable, corte completo",xlabel="Porcentaje sobre todos los registros")
 ax.spines[["top","right"]].set_visible(False);ax.grid(axis="x",color=GRID,lw=.6);ax.set_axisbelow(True);ax.set_xlim(0,110)
 for i,r in enumerate(quality):ax.text(r["porcentaje_sin_informacion"]+.7,i,f'{r["porcentaje_sin_informacion"]:.3f} %',va="center",fontsize=8)
 guardar(fig,out,"04_sin_informacion.png")
 fig,axs=plt.subplots(2,2,figsize=(9,5.5))
 for ax,(name,st),label in zip(axs.flat,d["estadisticas"].items(),["Peso (g)","Talla (cm)","Gestación (semanas)","Edad materna (años)"]):
  ax.bxp([dict(med=st["mediana"],q1=st["q1"],q3=st["q3"],whislo=st["bigote_inferior"],whishi=st["bigote_superior"],fliers=[])],positions=[1],widths=.45,patch_artist=True,boxprops={"facecolor":LIGHT},medianprops={"color":BLUE,"linewidth":2})
  ax.set_title(label,fontsize=10);ax.set_xticks([]);style(ax)
  ax.text(.5,-.13,f'Alertas IQR: {miles(st["alertas_iqr"])} ({st["porcentaje_alertas"]:.2f} %)',transform=ax.transAxes,ha="center",fontsize=8)
 fig.suptitle("Distribuciones numéricas: cajas y bigotes de 1,5 IQR",fontsize=12)
 fig.tight_layout(rect=[0,0,1,.95],h_pad=3)
 guardar(fig,out,"05_distribuciones_numericas.png")
 print("Cinco gráficos generados.")
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--fase",type=Path,default=BASE);main(p.parse_args().fase)

