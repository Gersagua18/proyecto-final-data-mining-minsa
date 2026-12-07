"""Lectura de los conjuntos temporales preparados para ETS y SARIMA."""
from pathlib import Path
import csv,json
BASE=Path(__file__).resolve().parent.parent
def _base(base):return Path(base) if base is not None else BASE
def _config(codigo,nivel,base=None):
 root=_base(base)
 config=json.loads((root/"datos_preparados/protocolo_temporal.json").read_text(encoding="utf-8"))
 if nivel not in config["niveles"]:raise ValueError("Nivel no definido.")
 window=next((w for w in config["ventanas"] if w["codigo"]==codigo),None)
 if window is None:raise ValueError("Ventana no definida.")
 return root,window
def _leer(path):
 with path.open(encoding="utf-8-sig",newline="") as f:rows=list(csv.DictReader(f))
 for row in rows:
  for key in ("anio","mes","nacidos_vivos","horizonte","rezago_12"):
   if key in row:row[key]=int(row[key])
 return rows
def _desplazar(periodo,k):
 year,month=map(int,periodo[:7].split("-"));n=year*12+month-1+k
 return f"{n//12:04}-{n%12+1:02}"
def cargar_entrada(codigo,nivel="departamental",base=None):
 root,window=_config(codigo,nivel,base)
 folder=root/"datos_preparados/ventanas"/codigo/nivel
 history=_leer(folder/"historia.csv");inputs=_leer(folder/"entradas.csv")
 if not history or not inputs:raise ValueError("Ventana vacía.")
 if any(r["fecha_mes"][:7]>window["origen"] for r in history):raise ValueError("Historia con información futura.")
 if any("nacidos_vivos" in r for r in inputs):raise ValueError("Las entradas no deben contener objetivos.")
 lookup={(r["id_serie"],r["fecha_mes"][:7]):r["nacidos_vivos"] for r in history}
 for row in inputs:
  target=row["fecha_mes"][:7];lag=_desplazar(target,-12)
  if not 1<=row["horizonte"]<=window["horizonte"] or target!=_desplazar(window["origen"],row["horizonte"]):
   raise ValueError("Horizonte no coherente con el origen.")
  if lag>window["origen"] or lookup.get((row["id_serie"],lag))!=row["rezago_12"]:
   raise ValueError("El rezago no procede de la historia disponible.")
 return dict(origen=window["origen"],horizonte=window["horizonte"],historia=history,entradas=inputs)
def cargar_objetivos(codigo,nivel="departamental",permitir_prueba=False,base=None):
 root,window=_config(codigo,nivel,base)
 if not window["objetivos_disponibles"]:raise ValueError("La demostración no tiene objetivos observados.")
 if window["uso"] in ("prueba","contraste") and not permitir_prueba:
  raise ValueError("Objetivos reservados para evaluación: indique permitir_prueba=True.")
 return _leer(root/"datos_preparados/ventanas"/codigo/nivel/"objetivos.csv")
def cargar_panel(nivel="departamental",base=None):
 name={"departamental":"panel_departamental.csv","nacional":"serie_nacional.csv","desconocido":"domicilio_desconocido.csv"}.get(nivel)
 if name is None:raise ValueError("Nivel no definido.")
 return _leer(_base(base)/"datos_preparados"/name)

