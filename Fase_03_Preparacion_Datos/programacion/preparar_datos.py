"""Preparación del CNV para pronóstico mensual. Conserva la fuente original.
Ejecutar desde el proyecto: python Fase_03_Preparacion_Datos/programacion/preparar_datos.py --salida Repeticiones/Fase03_revision
"""
from pathlib import Path
from collections import Counter
from datetime import date,datetime,timezone,timedelta
import argparse,csv,hashlib,json,re,time

BASE=Path(__file__).resolve().parent
CAMPOS=["id_serie","departamento","fecha_mes","anio","mes","nacidos_vivos"]
ENTRADAS=["id_serie","departamento","origen","fecha_mes","anio","mes","horizonte","rezago_12"]
OBJETIVOS=["id_serie","fecha_mes","nacidos_vivos"]
VENTANAS=[
 ("V2024_S1","validacion","2023-12",6),
 ("V2024_S2","validacion","2024-06",6),
 ("T2025_S1","prueba","2024-12",6),
 ("T2025_S2","prueba","2025-06",6),
 ("C2026_PARCIAL","contraste","2025-12",5),
 ("DEMO2026","demostracion","2026-05",6)]
def desplazar(mes,numero):
 year,month=map(int,mes[:7].split("-"));index=year*12+month-1+numero
 return f"{index//12:04}-{index%12+1:02}"
def csv_salida(path,rows,headers):
 path.parent.mkdir(parents=True,exist_ok=True)
 with path.open("w",encoding="utf-8-sig",newline="") as f:
  writer=csv.DictWriter(f,fieldnames=headers,quoting=csv.QUOTE_NONNUMERIC)
  writer.writeheader();writer.writerows(rows)
def sha(path):
 h=hashlib.sha256()
 with path.open("rb") as f:
  for block in iter(lambda:f.read(1024*1024),b""):h.update(block)
 return h.hexdigest()
def preparar(project,out):
 out=Path(out).resolve()
 if out.exists():raise FileExistsError("La carpeta de salida ya existe. Indica --salida con una carpeta nueva para conservar la versión entregada.")
 begin=time.monotonic();out.mkdir(parents=True,exist_ok=False)
 tables=out/"tablas";tables.mkdir(exist_ok=True);data=out/"datos_preparados";data.mkdir(exist_ok=True)
 ref=json.loads((project/"Fase_02_Comprension_Datos/perfil_datos.json").read_text(encoding="utf-8"))
 source=project/"Datos/Originales/DATOS_ABIERTOS_CNV_31052026.CSV"
 catalog={r["codigo"]:r["departamento"] for r in ref["departamentos"]}
 assert len(catalog)==25 and all(re.fullmatch(r"\d{2}",code) for code in catalog)
 header=[];digest=hashlib.sha256();stats=Counter();monthly=Counter();territory=Counter();unknown=Counter()
 audit=[]
 with source.open("rb") as f:
  raw=f.readline();digest.update(raw);header=raw.decode("utf-8-sig").rstrip("\r\n").split(";")
  assert len(header)==22 and header[11]=="DESC_OCUPACION" and header[17]=="IdUbigeoInei"
  pos=[header.index(k) for k in ("FecNac_Año","FecNac_Mes","IdUbigeoInei")]
  for lineno,raw in enumerate(f,2):
   digest.update(raw);line=raw.decode("utf-8").rstrip("\r\n")
   if not line:raise ValueError(f"Línea vacía inesperada: {lineno}")
   stats["leidos"]+=1;parts=line.split(";");original_len=len(parts)
   if original_len!=22:
    candidate=parts[:11]+[";".join(parts[11:-10])]+parts[-10:]
    safe=(original_len>22 and len(candidate)==22 and re.fullmatch(r"\d{4}",candidate[0])
      and all(re.fullmatch(r"(?:-1|>=5|\d+)",candidate[j].strip()) for j in (12,13,14))
      and re.fullmatch(r"(?:\d{6}|-1)",candidate[17].strip())
      and candidate[19].strip() in {"ESTABLECIMIENTO DE SALUD","DOMICILIO","OTRO","CENTRO DE TRABAJO","VIA PUBLICA","IGNORADO"})
    if not safe:raise ValueError(f"Estructura no interpretable en línea {lineno}")
    parts=candidate;stats["estructura_reconstruida"]+=1
    audit.append(dict(linea_original=lineno,campos_originales=original_len,campos_interpretados=22,regla="L01",accion="Interpretar separadores de ocupación sin descartar el nacimiento"))
   selected=[parts[i] for i in pos]
   stats["celdas_espacios_seleccionados"]+=sum(value!=value.strip() for value in selected)
   y,m,geo=[v.strip() for v in selected]
   if not (re.fullmatch(r"\d{4}",y) and re.fullmatch(r"\d{2}",m) and 1<=int(m)<=12):
    raise ValueError(f"Fecha no válida en línea {lineno}")
   period=f"{y}-{m}"
   if not ref["primer_mes"]<=period<=ref["ultimo_mes"]:raise ValueError(f"Fecha fuera del corte: {period}")
   stats["fechas_validas"]+=1;monthly[period]+=1
   if re.fullmatch(r"\d{6}",geo) and geo[:2] in catalog:
    territory[(geo[:2],period)]+=1;stats["domicilio_identificado"]+=1
   elif geo in {"-1","","IGNORADO"}:
    unknown[period]+=1;stats["domicilio_desconocido"]+=1
   else:raise ValueError(f"Ubigeo inesperado en línea {lineno}: {geo}")
   if stats["leidos"]%1000000==0:print(f"Preparados {stats['leidos']:,} registros.",flush=True)
 digest=digest.hexdigest()
 assert digest==ref["sha256"],"La fuente no coincide con el corte revisado."
 assert stats["leidos"]==ref["registros"]
 periods=[];p=ref["primer_mes"]
 while p<=ref["ultimo_mes"]:periods.append(p);p=desplazar(p,1)
 assert set(periods)==set(monthly)
 absent=[(code,p) for code in catalog for p in periods if (code,p) not in territory]
 if absent:raise ValueError("Hay combinaciones ausentes: investigar antes de asignar ceros.")
 def fila(code,name,p,count):
  return dict(id_serie=code,departamento=name,fecha_mes=p+"-01",anio=int(p[:4]),mes=int(p[5:]),nacidos_vivos=count)
 panel=[fila(code,name,p,territory[(code,p)]) for code,name in sorted(catalog.items()) for p in periods]
 national=[fila("PE","PERÚ",p,monthly[p]) for p in periods]
 nd=[fila("ND","DOMICILIO DESCONOCIDO",p,unknown[p]) for p in periods]
 for filename,rows in [("panel_departamental.csv",panel),("serie_nacional.csv",national),("domicilio_desconocido.csv",nd)]:
  csv_salida(data/filename,rows,CAMPOS)
 calendar=[dict(fecha_mes=p+"-01",anio=int(p[:4]),mes=int(p[5:]),mes_ordinal=i+1) for i,p in enumerate(periods)]
 csv_salida(data/"calendario_mensual.csv",calendar,list(calendar[0]))
 catrows=[dict(id_serie=k,departamento=v,origen="Catálogo de ámbitos utilizado en fase 2") for k,v in sorted(catalog.items())]
 csv_salida(data/"catalogo_territorial.csv",catrows,list(catrows[0]))
 selection=[]
 for name in header:
  chosen=name in {"FecNac_Año","FecNac_Mes","IdUbigeoInei"}
  reason=("Define el año del conteo mensual." if name=="FecNac_Año" else
   "Define el mes del conteo mensual." if name=="FecNac_Mes" else
   "Permite identificar el ámbito de domicilio materno." if name=="IdUbigeoInei" else
   "No interviene en el conteo por mes y domicilio; los nacimientos se conservan.")
  selection.append(dict(variable=name,decision="Seleccionada" if chosen else "Fuera del panel",justificacion=reason))
 csv_salida(tables/"seleccion_variables.csv",selection,list(selection[0]))
 rules=[
  dict(regla="L01",proceso="Lectura estructural",accion="Interpretar separadores adicionales en ocupación para recuperar la estructura de 22 campos",afectados=stats["estructura_reconstruida"],unidad="líneas",registros_eliminados=0),
  dict(regla="L02",proceso="Espacios de campos seleccionados",accion="Eliminar espacios laterales solo en año, mes y domicilio antes de validar",afectados=stats["celdas_espacios_seleccionados"],unidad="celdas",registros_eliminados=0),
  dict(regla="L03",proceso="Año y mes",accion="Comprobar formato y rango dentro del corte; no corregir por suposición",afectados=0,unidad="valores inválidos",registros_eliminados=0),
  dict(regla="L04",proceso="Domicilio desconocido",accion="Conservar aparte, sin imputar ni redistribuir",afectados=stats["domicilio_desconocido"],unidad="registros",registros_eliminados=0),
  dict(regla="L05",proceso="Atributos clínicos y duplicación",accion="No filtrar nacimientos por peso, talla, edad o coincidencia de atributos",afectados=0,unidad="registros eliminados",registros_eliminados=0)]
 csv_salida(tables/"reporte_limpieza.csv",rules,list(rules[0]))
 csv_salida(tables/"auditoria_estructura.csv",audit,["linea_original","campos_originales","campos_interpretados","regla","accion"])
 reconciliation=[]
 for p in periods:
  known=sum(territory[(c,p)] for c in catalog)
  reconciliation.append(dict(periodo=p,original=monthly[p],panel_departamental=known,domicilio_desconocido=unknown[p],
   reconstruido=known+unknown[p],diferencia=monthly[p]-known-unknown[p]))
 csv_salida(tables/"conciliacion_mensual.csv",reconciliation,list(reconciliation[0]))
 volume=[
 dict(etapa="Fuente original",filas=stats["leidos"],columnas=22,nacimientos_representados=stats["leidos"],unidad="registro individual"),
 dict(etapa="Después de seleccionar",filas=stats["leidos"],columnas=3,nacimientos_representados=stats["leidos"],unidad="registro seleccionado durante lectura"),
 dict(etapa="Después de limpiar",filas=stats["leidos"],columnas=3,nacimientos_representados=stats["leidos"],unidad="registro seleccionado durante lectura"),
 dict(etapa="Panel departamental",filas=len(panel),columnas=6,nacimientos_representados=sum(r["nacidos_vivos"] for r in panel),unidad="territorio-mes"),
 dict(etapa="Domicilio desconocido",filas=len(nd),columnas=6,nacimientos_representados=sum(r["nacidos_vivos"] for r in nd),unidad="mes de domicilio desconocido"),
 dict(etapa="Serie nacional",filas=len(national),columnas=6,nacimientos_representados=sum(r["nacidos_vivos"] for r in national),unidad="mes nacional; no sumar al panel")]
 csv_salida(tables/"volumen_y_registros_conservados.csv",volume,list(volume[0]))
 lineage=[
 ["id_serie","Texto de dos caracteres; PE/ND en series separadas","Prefijo del ubigeo","Identifica el ámbito, sin perder ceros iniciales."],
 ["departamento","Texto","Catálogo territorial de fase 2","Permite interpretar el código territorial."],
 ["fecha_mes","Fecha YYYY-MM-01","Año y mes del nacimiento","Etiqueta mensual; el día 01 no es el día real del nacimiento."],
 ["anio","Entero","FecNac_Año","Conserva el año para ordenar y verificar."],
 ["mes","Entero 1–12","FecNac_Mes","Representa el mes del calendario."],
 ["nacidos_vivos","Entero no negativo","Conteo de registros por clave","Variable objetivo del pronóstico; no es una tasa."]]
 csv_salida(tables/"diccionario_datos_preparados.csv",[dict(zip(["campo","tipo","procedencia","significado"],r)) for r in lineage],["campo","tipo","procedencia","significado"])
 diccionario_entradas=[{'campo': 'id_serie', 'tipo': 'Texto', 'significado': 'Código territorial de dos caracteres o PE para la serie nacional.'}, {'campo': 'departamento', 'tipo': 'Texto', 'significado': 'Nombre que permite interpretar el código de la serie.'}, {'campo': 'origen', 'tipo': 'YYYY-MM', 'significado': 'Último mes de la historia que puede recibir el ajuste.'}, {'campo': 'fecha_mes', 'tipo': 'YYYY-MM-01', 'significado': 'Mes para el que se emite el pronóstico.'}, {'campo': 'anio', 'tipo': 'Entero', 'significado': 'Año del mes que se pronostica.'}, {'campo': 'mes', 'tipo': 'Entero 1–12', 'significado': 'Mes del calendario del horizonte.'}, {'campo': 'horizonte', 'tipo': 'Entero', 'significado': 'Paso desde el origen: 1–6; en el contraste parcial, 1–5.'}, {'campo': 'rezago_12', 'tipo': 'Entero no negativo', 'significado': 'Conteo del mismo mes del año anterior, obtenido de la historia del propio origen.'}]
 csv_salida(tables/"diccionario_entradas_pronostico.csv",diccionario_entradas,["campo","tipo","significado"])
 summary_windows=[]
 for code,purpose,origin,h in VENTANAS:
  targets=[desplazar(origin,k) for k in range(1,h+1)]
  for level,full in [("departamental",panel),("nacional",national)]:
   history=[r for r in full if r["fecha_mes"][:7]<=origin]
   lookup={(r["id_serie"],r["fecha_mes"][:7]):r["nacidos_vivos"] for r in history}
   ids=sorted({r["id_serie"] for r in full})
   names={r["id_serie"]:r["departamento"] for r in full}
   inputs=[]
   for sid in ids:
    for k,p in enumerate(targets,1):
     lag=desplazar(p,-12)
     assert lag<=origin and (sid,lag) in lookup
     inputs.append(dict(id_serie=sid,departamento=names[sid],origen=origin,fecha_mes=p+"-01",
      anio=int(p[:4]),mes=int(p[5:]),horizonte=k,rezago_12=lookup[(sid,lag)]))
   folder=data/"ventanas"/code/level
   csv_salida(folder/"historia.csv",history,CAMPOS);csv_salida(folder/"entradas.csv",inputs,ENTRADAS)
   if purpose!="demostracion":
    actual=[dict(id_serie=r["id_serie"],fecha_mes=r["fecha_mes"],nacidos_vivos=r["nacidos_vivos"]) for r in full if r["fecha_mes"][:7] in targets]
    assert len(actual)==h*len(ids);csv_salida(folder/"objetivos.csv",actual,OBJETIVOS)
  summary_windows.append(dict(codigo=code,uso=purpose,origen=origin,primer_objetivo=targets[0],ultimo_objetivo=targets[-1],horizonte=h,
   meses_historia=sum(p<=origin for p in periods),objetivos_disponibles=purpose!="demostracion"))
 csv_salida(tables/"particiones_temporales.csv",summary_windows,list(summary_windows[0]))
 config=dict(corte=ref["ultimo_mes"],inicio=ref["primer_mes"],codificacion="utf-8-sig",delimitador=",",
  frecuencia="mensual",fecha_mes="Primer día técnico del mes; no fecha individual de nacimiento",
  origen="Mes de cierre de la historia disponible",niveles=["departamental","nacional"],ventanas=summary_windows)
 (data/"protocolo_temporal.json").write_text(json.dumps(config,ensure_ascii=False,indent=2),encoding="utf-8")
 expected=sum(r["nacidos_vivos"] for r in panel)+sum(r["nacidos_vivos"] for r in nd)
 checks={
 "fuente_identica_a_fase2":digest==ref["sha256"],
 "registros_conservados":expected==stats["leidos"]==ref["registros"],
 "cero_diferencia_en_cada_mes":all(r["diferencia"]==0 for r in reconciliation),
 "panel_regular":len(panel)==25*137 and len({(r["id_serie"],r["fecha_mes"]) for r in panel})==len(panel),
 "cero_fechas_fuera_de_corte":len(periods)==137 and len(national)==137,
 "catalogo_y_calendario_sin_claves_duplicadas":len(catalog)==25 and len({r["fecha_mes"] for r in calendar})==137,
 "valores_enteros_no_negativos":all(isinstance(r["nacidos_vivos"],int) and r["nacidos_vivos"]>=0 for r in panel+national+nd)}
 assert all(checks.values()),checks
 result=dict(fecha=datetime.now(timezone(timedelta(hours=-5))).date().isoformat(),version_estudio="2026-11-30",fuente=source.name,sha256=digest,registros=stats["leidos"],campos_originales=22,
  campos_seleccionados=3,reglas_limpieza=rules,estructura_reconstruida=stats["estructura_reconstruida"],
  espacios_campos_seleccionados=stats["celdas_espacios_seleccionados"],registros_excluidos=0,imputaciones=0,deduplicaciones=0,
  conocidos=stats["domicilio_identificado"],desconocidos=stats["domicilio_desconocido"],
  filas_panel=len(panel),filas_nacional=len(national),filas_desconocidos=len(nd),meses=len(periods),campos_preparados=CAMPOS,
  volumen=volume,ventanas=summary_windows,conciliacion=reconciliation,verificaciones=checks,correcto=all(checks.values()),
  datos_individuales_exportados=False,duracion_segundos=round(time.monotonic()-begin,2))
 (out/"resumen_preparacion.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
 manifest={str(p.relative_to(out)).replace("\\","/"):sha(p) for p in sorted(data.rglob("*")) if p.is_file()}
 (out/"manifiesto_datos.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({k:result[k] for k in ("registros","estructura_reconstruida","conocidos","desconocidos","filas_panel","correcto","duracion_segundos")},ensure_ascii=False),flush=True)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--proyecto",type=Path,default=BASE.parent.parent);p.add_argument("--salida",type=Path,default=BASE.parent)
 args=p.parse_args();preparar(args.proyecto,args.salida)

