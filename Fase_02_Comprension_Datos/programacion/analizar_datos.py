"""Perfilado descriptivo del CNV. No exporta registros individuales limpios.
Uso: python analizar_datos.py --fuente ruta.csv --salida carpeta_fase_2
"""
from pathlib import Path
from collections import Counter
from datetime import date,datetime,timezone,timedelta
import argparse,csv,hashlib,json,math,re,time

BASE=Path(__file__).resolve().parent
DEPARTAMENTOS=dict(zip([f"{i:02}" for i in range(1,26)],[
"Amazonas","Áncash","Apurímac","Arequipa","Ayacucho","Cajamarca","Callao",
"Cusco","Huancavelica","Huánuco","Ica","Junín","La Libertad","Lambayeque",
"Lima","Loreto","Madre de Dios","Moquegua","Pasco","Piura","Puno",
"San Martín","Tacna","Tumbes","Ucayali"]))
MISSING={"","-1","IGNORADO"}
NUMERIC={"FecNac_Año","FecNac_Mes","PESO_NACIDO","TALLA_NACIDO","DUR_EMB_PARTO","Edad_Madre"}
ORDINAL={"Num_embar_madre","Hijos_vivo_madre","Hijos_fallec_madre"}
EVALUABLE=NUMERIC|ORDINAL|{"nacmuer_abort_madre","IdUbigeoInei","Ipress"}

def guardar_csv(path,rows,headers=None):
 rows=list(rows)
 if headers is None:headers=list(rows[0])
 with path.open("w",encoding="utf-8-sig",newline="") as f:
  w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(rows)
def pct(a,b):return 100*a/b if b else None

def estadisticas(counter):
 pairs=sorted(counter.items());n=sum(counter.values())
 if not n:return None
 def rank(k):
  cumulative=0
  for value,weight in pairs:
   cumulative+=weight
   if cumulative>k:return value
 def quantile(p):
  h=(n-1)*p;lo=math.floor(h);hi=math.ceil(h)
  return rank(lo)+(h-lo)*(rank(hi)-rank(lo))
 q1,med,q3=[quantile(p) for p in (.25,.5,.75)]
 iqr=q3-q1;lower=q1-1.5*iqr;upper=q3+1.5*iqr
 inside=[v for v,_ in pairs if lower<=v<=upper]
 out=sum(c for v,c in pairs if v<lower or v>upper)
 mean=sum(v*c for v,c in pairs)/n
 return dict(n=n,media=mean,minimo=pairs[0][0],q1=q1,mediana=med,q3=q3,
 maximo=pairs[-1][0],iqr=iqr,limite_inferior=lower,limite_superior=upper,
 bigote_inferior=min(inside),bigote_superior=max(inside),alertas_iqr=out,
 porcentaje_alertas=pct(out,n),desviacion=math.sqrt(sum(c*(v-mean)**2 for v,c in pairs)/n))

def analizar(source,out):
 out=Path(out).resolve()
 if out.exists():raise FileExistsError("La carpeta de salida ya existe. Indica --salida con una carpeta nueva para conservar la versión entregada.")
 begin=time.monotonic();out.mkdir(parents=True,exist_ok=False)
 tables=out/"tablas";tables.mkdir(exist_ok=True)
 counts=Counter();monthly=Counter();territory=Counter();unknown=Counter()
 digest=hashlib.sha256();anomalies=[]
 with source.open("rb") as stream:
  raw=stream.readline();digest.update(raw)
  header=raw.decode("utf-8-sig").rstrip("\r\n").split(";")
  assert len(header)==22 and header[11]=="DESC_OCUPACION" and header[17]=="IdUbigeoInei"
  freq=[Counter() for _ in header]
  for physical,raw in enumerate(stream,2):
   digest.update(raw)
   line=raw.decode("utf-8").rstrip("\r\n")
   if not line:
    counts["lineas_vacias"]+=1;continue
   counts["registros"]+=1
   parts=line.split(";")
   if len(parts)!=22:
    # El punto y coma sin comillas aparece en el texto libre de ocupación.
    # Su interpretación permite el perfilado; el archivo fuente queda intacto.
    candidate=parts[:11]+[";".join(parts[11:-10])]+parts[-10:]
    safe=(len(parts)>22 and len(candidate)==22
      and re.fullmatch(r"\d{4}",candidate[0])
      and all(re.fullmatch(r"(?:-1|>=5|\d+)",candidate[j].strip()) for j in (12,13,14))
      and re.fullmatch(r"(?:\d{6}|-1)",candidate[17].strip())
      and candidate[19].strip() in ("ESTABLECIMIENTO DE SALUD","DOMICILIO","OTRO","CENTRO DE TRABAJO","VIA PUBLICA","IGNORADO"))
    if not safe:raise ValueError(f"Línea {physical}: estructura no interpretable.")
    anomalies.append(dict(linea=physical,campos_originales=len(parts),campo="DESC_OCUPACION"))
    parts=candidate
   for c,v in zip(freq,parts):c[v]+=1
   y,m,geo=parts[0].strip(),parts[1].strip(),parts[17].strip()
   if re.fullmatch(r"\d{4}",y) and re.fullmatch(r"\d{2}",m) and 1<=int(m)<=12 and "2015"<=y<="2026" and (int(y),int(m))<=(2026,5):
    period=f"{y}-{m}";monthly[period]+=1
    if re.fullmatch(r"\d{6}",geo) and geo[:2] in DEPARTAMENTOS:
     territory[(geo[:2],period)]+=1
    else:unknown[period]+=1
   else:counts["fecha_invalida"]+=1
   if counts["registros"]%1000000==0:print(f"Perfilados {counts['registros']:,} registros.",flush=True)
 n=counts["registros"]
 quality=[];numeric={};allfreq=[]
 for name,c in zip(header,freq):
  normalized=Counter()
  for raw,count in c.items():normalized[raw.strip()]+=count
  empty=normalized[""];minus=normalized["-1"];ignored=sum(v for k,v in normalized.items() if k.upper()=="IGNORADO")
  missing=empty+minus+ignored
  spaces=sum(v for k,v in c.items() if k!=k.strip())
  invalid=0
  for value,count in normalized.items():
   allfreq.append(dict(variable=name,valor=value,frecuencia=count))
   if value.upper() in MISSING:continue
   valid=True
   if name in NUMERIC:
    try:valid=math.isfinite(float(value)) and (name=="TALLA_NACIDO" or float(value).is_integer())
    except ValueError:valid=False
   elif name in ORDINAL:valid=value in {"1","2","3","4",">=5"}
   elif name=="nacmuer_abort_madre":valid=value.upper() in {"NINGUNO","11 A MAS","11 A MÁS"}|{str(i) for i in range(1,11)}
   elif name=="IdUbigeoInei":valid=bool(re.fullmatch(r"\d{6}",value)) and value[:2] in DEPARTAMENTOS
   elif name=="Ipress":valid=bool(re.fullmatch(r"\d{1,6}",value))
   if not valid:invalid+=count
  quality.append(dict(variable=name,distintos_originales=len(c),distintos_interpretados=len(normalized),
   vacios=empty,menos_uno=minus,ignorado=ignored,sin_informacion=missing,
   porcentaje_sin_informacion=pct(missing,n),completitud_pct=pct(n-missing,n),
   espacios_laterales=spaces,errores_formato_regla=invalid if name in EVALUABLE else None,
   validos_formales_no_missing_pct=pct(n-missing-invalid,n-missing) if name in EVALUABLE else None))
  if name in {"PESO_NACIDO","TALLA_NACIDO","DUR_EMB_PARTO","Edad_Madre"}:
   numbers=Counter()
   for k,v in normalized.items():
    if k.upper() not in MISSING:numbers[float(k)]+=v
   numeric[name]=estadisticas(numbers)
 periods=sorted(monthly);annual=Counter()
 for period,count in monthly.items():annual[period[:4]]+=count
 training=[p for p in periods if p<="2023-12"]
 train_annual=Counter()
 for p in training:train_annual[p[:4]]+=monthly[p]
 season=[]
 for month in range(1,13):
  vals=[100*monthly[f"{year}-{month:02}"]/(train_annual[year]/12) for year in sorted(train_annual)]
  st=estadisticas(Counter(vals))
  season.append(dict(mes=month,media_indice=st["media"],mediana=st["mediana"],q1=st["q1"],q3=st["q3"],n_anios=len(vals)))
 departments=[]
 for code,name in DEPARTAMENTOS.items():
  observed=[p for p in periods if (code,p) in territory]
  total=sum(territory[(code,p)] for p in periods)
  train=sum(territory[(code,p)] for p in training)
  departments.append(dict(codigo=code,departamento=name,registros=total,porcentaje_total=pct(total,n),
   meses_observados=len(observed),meses_esperados=len(periods),meses_ausentes=len(periods)-len(observed),
   registros_entrenamiento=train,participacion_entrenamiento_pct=pct(train,sum(monthly[p]-unknown[p] for p in training))))
 annual_rows=[dict(anio=y,registros=annual[y],meses=sum(p.startswith(y) for p in periods),
   variacion_pct=pct(annual[y]-annual[str(int(y)-1)],annual[str(int(y)-1)]) if y not in ("2015","2026") else "") for y in sorted(annual)]
 monthly_rows=[dict(periodo=p,registros=monthly[p],domicilio_desconocido=unknown[p],
  porcentaje_desconocido=pct(unknown[p],monthly[p]),
  variacion_interanual_pct=pct(monthly[p]-monthly.get(f"{int(p[:4])-1}{p[4:]}",0),monthly.get(f"{int(p[:4])-1}{p[4:]}",0)) if int(p[:4])>2015 else "") for p in periods]
 guardar_csv(tables/"calidad_por_variable.csv",quality)
 guardar_csv(tables/"frecuencias_variables.csv",allfreq)
 guardar_csv(tables/"resumen_mensual.csv",monthly_rows)
 guardar_csv(tables/"resumen_anual.csv",annual_rows)
 guardar_csv(tables/"cobertura_territorial.csv",departments)
 guardar_csv(tables/"perfil_mensual_entrenamiento.csv",season)
 guardar_csv(tables/"estadisticas_numericas.csv",[dict(variable=k,**v) for k,v in numeric.items()])
 guardar_csv(tables/"incidencias_estructura.csv",anomalies,["linea","campos_originales","campo"])
 meta=json.loads((BASE/"metadatos_variables.json").read_text(encoding="utf-8"))
 assert [m["campo"] for m in meta]==header
 dictrows=[]
 for m,q in zip(meta,quality):
  dictrows.append(dict(variable=m["campo"],tipo_oficial=m["tipo_diccionario_oficial"],tipo_analitico=m["tipo_analitico"],
   definicion=m["definicion"],dominio=m["dominio_y_tratamiento"],distintos=q["distintos_interpretados"],sin_informacion=q["sin_informacion"],porcentaje_sin_informacion=q["porcentaje_sin_informacion"]))
 guardar_csv(tables/"diccionario_datos.csv",dictrows)
 valid_geo=sum(r["registros"] for r in departments)
 checks={
  "22_columnas_documentadas":len(header)==len(dictrows)==22,
  "frecuencias_cada_columna_coinciden":all(sum(c.values())==n for c in freq),
  "conteo_anual_coincide":sum(annual.values())==n,
  "conteo_mensual_coincide":sum(monthly.values())==n,
  "territorios_mas_desconocidos_coinciden":valid_geo+sum(unknown.values())==n,
  "meses_consecutivos":len(periods)==(int(periods[-1][:4])-int(periods[0][:4]))*12+int(periods[-1][5:])-int(periods[0][5:])+1,
  "fechas_dentro_del_corte":counts["fecha_invalida"]==0,
  "completitud_dentro_de_limites":all(0<=q["sin_informacion"]<=n and 0<=q["completitud_pct"]<=100 for q in quality),
  "patron_solo_2015_2023":len(training)==108 and season[0]["n_anios"]==9,
  "sin_conteos_negativos":all(v>=0 for v in monthly.values())}
 assert all(checks.values()),checks
 result=dict(fecha_revision=datetime.now(timezone(timedelta(hours=-5))).date().isoformat(),version_estudio="2026-11-30",fuente=source.name,bytes=source.stat().st_size,sha256=digest.hexdigest(),
  registros=n,variables=header,meses=len(periods),primer_mes=periods[0],ultimo_mes=periods[-1],
  anomalias_estructura=len(anomalies),lineas_vacias=counts["lineas_vacias"],fechas_invalidas=counts["fecha_invalida"],
  territorio_identificado=valid_geo,territorio_desconocido=sum(unknown.values()),
  celdas=n*22,calidad=quality,estadisticas=numeric,departamentos=departments,anual=annual_rows,mensual=monthly_rows,
  perfil_mensual=season,verificaciones=checks,correcto=all(checks.values()),duracion_segundos=round(time.monotonic()-begin,2))
 (out/"perfil_datos.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({k:result[k] for k in ("registros","meses","anomalias_estructura","territorio_desconocido","sha256","duracion_segundos","correcto")},ensure_ascii=False),flush=True)

if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument("--fuente",type=Path,default=BASE.parent.parent/"Datos/Originales/DATOS_ABIERTOS_CNV_31052026.CSV")
 parser.add_argument("--salida",type=Path,default=BASE.parent)
 args=parser.parse_args();analizar(args.fuente,args.salida)

