"""Visualizaciones de preparación y ventanas temporales."""
from pathlib import Path
from datetime import datetime
import argparse,json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Patch
BASE=Path(__file__).resolve().parent.parent
def main(base):
 d=json.loads((base/"resumen_preparacion.json").read_text(encoding="utf-8"))
 out=base/"graficos";out.mkdir(exist_ok=True)
 plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10})
 fmt=lambda x:f"{x:,}".replace(","," ")
 fig,ax=plt.subplots(figsize=(9,4.5));ax.set_axis_off();ax.set_xlim(0,1);ax.set_ylim(0,1)
 def box(x,y,t,fc="#EEF3F5"):
  ax.text(x,y,t,ha="center",va="center",bbox=dict(boxstyle="round,pad=0.8",facecolor=fc,edgecolor="#537B8A"),fontsize=10)
 def arrow(a,b):ax.annotate("",xy=b,xytext=a,arrowprops=dict(arrowstyle="-|>",color="#537B8A",lw=1.5))
 box(.20,.76,"Fuente original\n"+fmt(d["registros"])+" nacimientos\n22 variables")
 box(.69,.76,"Selección y limpieza\n"+fmt(d["registros"])+" nacimientos\n3 campos de interés")
 arrow((.39,.76),(.50,.76))
 box(.29,.28,"Domicilio identificado\n"+fmt(d["conocidos"])+" nacimientos\n"+fmt(d["filas_panel"])+" filas territorio-mes")
 box(.77,.28,"Domicilio desconocido\n"+fmt(d["desconocidos"])+" nacimientos\n137 filas mensuales","#F9F0E8")
 arrow((.63,.63),(.34,.43));arrow((.75,.63),(.77,.43))
 ax.text(.5,.02,"Conservamos todos los nacimientos: identificados + desconocidos = total nacional.",ha="center",fontsize=9)
 ax.set_title("De los registros individuales a las series mensuales",fontsize=12,pad=13)
 fig.savefig(out/"01_preparacion_y_conservacion.png",dpi=180,bbox_inches="tight");plt.close(fig)
 fig,ax=plt.subplots(figsize=(9,4.4));colors={"validacion":"#2C7185","prueba":"#D79A55","contraste":"#A77088","demostracion":"#7CA277"}
 start=datetime(2023,1,1);end=datetime(2026,12,1)
 def shift(p,k):
  y,m=map(int,p[:7].split("-"));ix=y*12+m-1+k
  return datetime(ix//12,ix%12+1,1)
 for i,w in enumerate(d["ventanas"]):
  finish=shift(w["origen"],1)
  a,b=mdates.date2num(start),mdates.date2num(finish)
  ax.barh(i,b-a,left=a,height=.53,color="#B7C9D0")
  target_end=mdates.date2num(shift(w["origen"],w["horizonte"]+1))
  ax.barh(i,target_end-b,left=b,height=.53,color=colors[w["uso"]])
 ax.set_yticks(range(len(d["ventanas"])),[w["codigo"] for w in d["ventanas"]]);ax.invert_yaxis()
 ticks=[datetime(y,m,1) for y in range(2023,2027) for m in (1,7)]
 ax.set_xticks(ticks,[("Ene " if t.month==1 else "Jul ")+str(t.year)[2:] for t in ticks])
 ax.set_xlim(start,end);ax.grid(axis="x",lw=.5,color="#d6dfe3");ax.set_axisbelow(True)
 ax.spines[["top","right"]].set_visible(False)
 ax.set_title("Historia y horizontes por ventana temporal",fontsize=12,pad=12)
 ax.set_xlabel("Detalle 2023–2026; la historia de todas las ventanas comienza en enero de 2015.")
 handles=[Patch(color="#B7C9D0",label="Historia")]+[Patch(color=colors[k],label=v) for k,v in [("validacion","Validación"),("prueba","Prueba"),("contraste","Contraste parcial"),("demostracion","Demostración")]]
 ax.legend(handles=handles,loc="upper center",bbox_to_anchor=(.5,-.22),ncol=3,frameon=False,fontsize=8)
 fig.savefig(out/"02_ventanas_temporales.png",dpi=180,bbox_inches="tight");plt.close(fig)
 print("Dos gráficos de preparación generados.")
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--fase",type=Path,default=BASE);main(p.parse_args().fase)

