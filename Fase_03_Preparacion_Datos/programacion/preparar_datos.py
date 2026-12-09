# -*- coding: utf-8 -*-
"""Fase 3. Preparación del CNV para el pronóstico departamental de nacidos vivos de madres
adolescentes (10 a 19 años, con subgrupos 10–14 y 15–19). Conserva intacta la fuente original.

Tareas CRISP-DM: seleccionar, limpiar, construir, integrar y formatear los datos.

Uso desde la carpeta principal del proyecto:
  python Fase_03_Preparacion_Datos/programacion/preparar_datos.py --salida Repeticiones/Fase03_revision
  python Fase_03_Preparacion_Datos/programacion/preparar_datos.py --actualizar
"""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone, timedelta
import argparse
import csv
import hashlib
import json
import re
import shutil
import time

BASE = Path(__file__).resolve().parent
EDAD_MIN, EDAD_MAX, CORTE_GRUPO = 10, 19, 14
CAMPOS_SELECCIONADOS = ("FecNac_Año", "FecNac_Mes", "Edad_Madre", "IdUbigeoInei")
CAMPOS = ["id_serie", "departamento", "fecha_mes", "anio", "mes",
          "nacidos_10_14", "nacidos_15_19", "nacidos_10_19", "total_cnv", "proporcion_10_19_pct"]
ENTRADAS = ["id_serie", "departamento", "corte", "fecha_mes", "anio", "mes", "horizonte", "rezago_12"]
OBJETIVOS = ["id_serie", "fecha_mes", "nacidos_10_19"]
RESUMEN_CORTE = ["id_serie", "departamento", "corte", "observado_ene_may", "observado_ene_may_anterior",
                 "referencia_ref12_jun_dic", "cierre_anio_anterior"]
# Cortes al 31 de mayo: 2019–2020 solo aportan errores previos para la primera selección,
# 2021–2025 se evalúan retrospectivamente y 2026 emite el pronóstico vigente.
CORTES = [(y, "seleccion_inicial" if y <= 2020 else "evaluacion_retrospectiva" if y <= 2025 else "emision_2026")
          for y in range(2019, 2027)]
HORIZONTE = 7  # junio a diciembre


def desplazar(periodo: str, k: int) -> str:
    y, m = map(int, periodo[:7].split("-"))
    i = y * 12 + m - 1 + k
    return f"{i // 12:04}-{i % 12 + 1:02}"


def csv_salida(path: Path, rows, headers):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=headers)
        w.writeheader()
        w.writerows(rows)


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def pct(a, b):
    return round(100 * a / b, 4) if b else 0.0


def preparar(project: Path, out: Path, actualizar: bool = False):
    out = Path(out).resolve()
    if out.exists() and not actualizar:
        raise FileExistsError("La salida ya existe: usa --salida con una carpeta nueva o --actualizar.")
    begin = time.monotonic()
    out.mkdir(parents=True, exist_ok=True)
    tables = out / "tablas"
    data = out / "datos_preparados"
    tables.mkdir(exist_ok=True)
    data.mkdir(exist_ok=True)
    for legado in ("ventanas", "cortes_mayo"):
        if (data / legado).exists():
            shutil.rmtree(data / legado)

    ref = json.loads((project / "Fase_02_Comprension_Datos/perfil_datos.json").read_text(encoding="utf-8"))
    source = project / "Datos/Originales/DATOS_ABIERTOS_CNV_31052026.CSV"
    catalog = {r["codigo"]: r["departamento"] for r in ref["departamentos"]}
    assert len(catalog) == 25

    stats = Counter()
    total_cnv = Counter()          # (codigo|ND, periodo) -> todos los nacimientos (denominador)
    adol = Counter()               # (codigo|ND, periodo, grupo) -> nacimientos adolescentes
    edad_fuera = Counter()         # tramo -> registros fuera de la población
    audit = []
    digest = hashlib.sha256()

    with source.open("rb") as f:
        raw = f.readline()
        digest.update(raw)
        header = raw.decode("utf-8-sig").rstrip("\r\n").split(";")
        assert len(header) == 22 and header[11] == "DESC_OCUPACION"
        pos = [header.index(k) for k in CAMPOS_SELECCIONADOS]
        for lineno, raw in enumerate(f, 2):
            digest.update(raw)
            line = raw.decode("utf-8").rstrip("\r\n")
            if not line:
                raise ValueError(f"Línea vacía inesperada: {lineno}")
            stats["leidos"] += 1
            parts = line.split(";")
            n_orig = len(parts)
            reconstruida = False
            # L01. Separadores no escapados dentro de DESC_OCUPACION (texto libre).
            if n_orig != 22:
                cand = parts[:11] + [";".join(parts[11:-10])] + parts[-10:]
                seguro = (n_orig > 22 and len(cand) == 22 and re.fullmatch(r"\d{4}", cand[0])
                          and re.fullmatch(r"\d+", cand[8].strip())
                          and all(re.fullmatch(r"(?:-1|>=5|\d+)", cand[j].strip()) for j in (12, 13, 14))
                          and re.fullmatch(r"(?:\d{6}|-1)", cand[17].strip()))
                if not seguro:
                    raise ValueError(f"Estructura no interpretable en línea {lineno}")
                parts = cand
                reconstruida = True
                stats["L01_reconstruidas"] += 1

            sel = [parts[i] for i in pos]
            # L02. Espacios laterales en los cuatro campos seleccionados.
            stats["L02_celdas_espacios"] += sum(v != v.strip() for v in sel)
            y, m, edad_s, geo = (v.strip() for v in sel)
            # L03. Fecha dentro del corte.
            if not (re.fullmatch(r"\d{4}", y) and re.fullmatch(r"\d{2}", m) and 1 <= int(m) <= 12):
                raise ValueError(f"Fecha no válida en línea {lineno}")
            periodo = f"{y}-{m}"
            if not ref["primer_mes"] <= periodo <= ref["ultimo_mes"]:
                raise ValueError(f"Fecha fuera del corte en línea {lineno}")
            # L04. Edad materna entera y verificable.
            if not re.fullmatch(r"\d{1,2}", edad_s):
                raise ValueError(f"Edad materna no entera en línea {lineno}")
            edad = int(edad_s)
            # L05. Domicilio: prefijo departamental o domicilio desconocido (ND).
            if re.fullmatch(r"\d{6}", geo) and geo[:2] in catalog:
                codigo = geo[:2]
            elif geo in ("-1", "", "IGNORADO"):
                codigo = "ND"
            else:
                raise ValueError(f"Ubigeo inesperado en línea {lineno}: {geo}")
            total_cnv[(codigo, periodo)] += 1

            if EDAD_MIN <= edad <= EDAD_MAX:
                grupo = "10_14" if edad <= CORTE_GRUPO else "15_19"
                stats["seleccionados_10_19"] += 1
                stats[f"seleccionados_{grupo}"] += 1
                adol[(codigo, periodo, grupo)] += 1
                if codigo == "ND":
                    stats["ND_10_19"] += 1
                    stats[f"ND_{grupo}"] += 1
                if reconstruida:
                    stats["L01_reconstruidas_10_19"] += 1
                    audit.append(dict(linea_original=lineno, campos_originales=n_orig, campos_interpretados=22,
                                      edad_madre=edad, codigo_territorial=codigo, periodo=periodo, regla="L01",
                                      accion="Reunir el texto de ocupación y conservar el nacimiento"))
            else:
                tramo = ("edad_0" if edad == 0 else "1_9" if edad < 10 else "20_34" if edad <= 34
                         else "35_49" if edad <= 49 else "50_mas")
                edad_fuera[tramo] += 1
            if stats["leidos"] % 1_000_000 == 0:
                print(f"Preparados {stats['leidos']:,} registros...", flush=True)

    digest = digest.hexdigest()
    assert digest == ref["sha256"], "La fuente no coincide con el corte revisado en la fase 2."
    assert stats["leidos"] == ref["registros"]

    periods = []
    p = ref["primer_mes"]
    while p <= ref["ultimo_mes"]:
        periods.append(p)
        p = desplazar(p, 1)
    assert len(periods) == 137

    # ---------------- CONSTRUIR + INTEGRAR (catálogo, calendario y denominador CNV) ----------------
    def fila(code, name, per, d1014, d1519, tot):
        d1019 = d1014 + d1519
        return dict(id_serie=code, departamento=name, fecha_mes=per + "-01", anio=int(per[:4]), mes=int(per[5:]),
                    nacidos_10_14=d1014, nacidos_15_19=d1519, nacidos_10_19=d1019, total_cnv=tot,
                    proporcion_10_19_pct=pct(d1019, tot))

    panel = [fila(c, n, per, adol[(c, per, "10_14")], adol[(c, per, "15_19")], total_cnv[(c, per)])
             for c, n in sorted(catalog.items()) for per in periods]
    nd = [fila("ND", "DOMICILIO DESCONOCIDO", per, adol[("ND", per, "10_14")], adol[("ND", per, "15_19")],
               total_cnv[("ND", per)]) for per in periods]
    nacional = []
    for per in periods:
        a = sum(adol[(c, per, "10_14")] for c in list(catalog) + ["ND"])
        b = sum(adol[(c, per, "15_19")] for c in list(catalog) + ["ND"])
        t = sum(total_cnv[(c, per)] for c in list(catalog) + ["ND"])
        nacional.append(fila("PE", "PERÚ", per, a, b, t))

    ceros = {g: sum(1 for r in panel if r[f"nacidos_{g}"] == 0) for g in ("10_14", "15_19", "10_19")}
    csv_salida(data / "panel_departamental.csv", panel, CAMPOS)
    csv_salida(data / "serie_nacional.csv", nacional, CAMPOS)
    csv_salida(data / "domicilio_desconocido.csv", nd, CAMPOS)
    calendario = [dict(fecha_mes=per + "-01", anio=int(per[:4]), mes=int(per[5:]), mes_ordinal=i + 1,
                       anio_completo=int(per[:4]) <= 2025) for i, per in enumerate(periods)]
    csv_salida(data / "calendario_mensual.csv", calendario, list(calendario[0]))
    catrows = [dict(id_serie=k, departamento=v, prefijo_ubigeo=k) for k, v in sorted(catalog.items())]
    csv_salida(data / "catalogo_territorial.csv", catrows, list(catrows[0]))

    # ---------------- FORMATEAR: cortes al 31 de mayo y horizonte junio–diciembre ----------------
    series = {"departamental": panel, "nacional": nacional}
    lookup = {(r["id_serie"], r["fecha_mes"][:7]): r for r in panel + nacional}
    resumen_cortes = []
    for anio, uso in CORTES:
        corte = f"{anio}-05"
        objetivos_mes = [desplazar(corte, k) for k in range(1, HORIZONTE + 1)]
        for nivel, full in series.items():
            ids = sorted({r["id_serie"] for r in full})
            names = {r["id_serie"]: r["departamento"] for r in full}
            historia = [r for r in full if r["fecha_mes"][:7] <= corte]
            entradas, objetivos, resumen = [], [], []
            for sid in ids:
                for k, per in enumerate(objetivos_mes, 1):
                    lag = desplazar(per, -12)
                    assert lag <= corte
                    entradas.append(dict(id_serie=sid, departamento=names[sid], corte=corte, fecha_mes=per + "-01",
                                         anio=int(per[:4]), mes=int(per[5:]), horizonte=k,
                                         rezago_12=lookup[(sid, lag)]["nacidos_10_19"]))
                    if uso != "emision_2026":
                        objetivos.append(dict(id_serie=sid, fecha_mes=per + "-01",
                                              nacidos_10_19=lookup[(sid, per)]["nacidos_10_19"]))
                obs = sum(lookup[(sid, f"{anio}-{mm:02}")]["nacidos_10_19"] for mm in range(1, 6))
                obs_prev = sum(lookup[(sid, f"{anio - 1}-{mm:02}")]["nacidos_10_19"] for mm in range(1, 6))
                ref12 = sum(lookup[(sid, f"{anio - 1}-{mm:02}")]["nacidos_10_19"] for mm in range(6, 13))
                resumen.append(dict(id_serie=sid, departamento=names[sid], corte=corte, observado_ene_may=obs,
                                    observado_ene_may_anterior=obs_prev, referencia_ref12_jun_dic=ref12,
                                    cierre_anio_anterior=obs_prev + ref12))
            folder = data / "cortes_mayo" / f"C{anio}_05" / nivel
            csv_salida(folder / "historia.csv", historia, CAMPOS)
            csv_salida(folder / "entradas.csv", entradas, ENTRADAS)
            csv_salida(folder / "resumen_corte.csv", resumen, RESUMEN_CORTE)
            if objetivos:
                csv_salida(folder / "objetivos.csv", objetivos, OBJETIVOS)
        resumen_cortes.append(dict(codigo=f"C{anio}_05", uso=uso, corte=corte, primer_objetivo=objetivos_mes[0],
                                   ultimo_objetivo=objetivos_mes[-1], horizonte=HORIZONTE,
                                   meses_historia=sum(per <= corte for per in periods),
                                   objetivos_disponibles=uso != "emision_2026"))
    csv_salida(tables / "particiones_temporales.csv", resumen_cortes, list(resumen_cortes[0]))
    protocolo = dict(corte_fuente=ref["ultimo_mes"], inicio=ref["primer_mes"], codificacion="utf-8-sig", delimitador=",",
                     frecuencia="mensual", variable_objetivo="nacidos_10_19",
                     desglose=["nacidos_10_14", "nacidos_15_19"], horizonte="junio–diciembre (7 meses)",
                     fecha_mes="Primer día técnico del mes; no es la fecha individual del nacimiento",
                     regla_seleccion="Dos cortes previos de mayo; menor suma de errores absolutos del total junio–diciembre",
                     niveles=list(series), cortes=resumen_cortes)
    (data / "protocolo_temporal.json").write_text(json.dumps(protocolo, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---------------- TABLAS DE AUDITORÍA ----------------
    seleccion = []
    motivos = {
        "FecNac_Año": "Sitúa el nacimiento en el año del conteo mensual.",
        "FecNac_Mes": "Define la frecuencia mensual del panel y del horizonte junio–diciembre.",
        "Edad_Madre": "Delimita la población objetivo de 10–19 años y separa 10–14 y 15–19.",
        "IdUbigeoInei": "Asigna el departamento de domicilio materno; -1 se conserva como ND.",
    }
    for name in header:
        elegido = name in motivos
        seleccion.append(dict(variable=name, decision="Seleccionada" if elegido else "Fuera del panel",
                              justificacion=motivos.get(name, "No define tiempo, edad ni domicilio; no filtra nacimientos.")))
    csv_salida(tables / "seleccion_variables.csv", seleccion, list(seleccion[0]))

    fuera_total = sum(edad_fuera.values())
    seleccion_filas = [
        dict(criterio="Fuente completa leída", registros=stats["leidos"], porcentaje_cnv=100.0),
        dict(criterio="Madres de 10–14 años (seleccionadas)", registros=stats["seleccionados_10_14"], porcentaje_cnv=pct(stats["seleccionados_10_14"], stats["leidos"])),
        dict(criterio="Madres de 15–19 años (seleccionadas)", registros=stats["seleccionados_15_19"], porcentaje_cnv=pct(stats["seleccionados_15_19"], stats["leidos"])),
        dict(criterio="Total seleccionado 10–19 años", registros=stats["seleccionados_10_19"], porcentaje_cnv=pct(stats["seleccionados_10_19"], stats["leidos"])),
        dict(criterio="Edad 0 (alerta, fuera del alcance)", registros=edad_fuera["edad_0"], porcentaje_cnv=pct(edad_fuera["edad_0"], stats["leidos"])),
        dict(criterio="Edad 1–9 (alerta, fuera del alcance)", registros=edad_fuera["1_9"], porcentaje_cnv=pct(edad_fuera["1_9"], stats["leidos"])),
        dict(criterio="Edad 20 a 61 años (fuera del alcance)", registros=edad_fuera["20_34"] + edad_fuera["35_49"] + edad_fuera["50_mas"],
             porcentaje_cnv=pct(edad_fuera["20_34"] + edad_fuera["35_49"] + edad_fuera["50_mas"], stats["leidos"])),
    ]
    csv_salida(tables / "seleccion_registros.csv", seleccion_filas, list(seleccion_filas[0]))

    reglas = [
        dict(regla="L01", proceso="Estructura del registro", accion="Reunir los separadores de DESC_OCUPACION y recuperar 22 campos",
             afectados=stats["L01_reconstruidas"], afectados_10_19=stats["L01_reconstruidas_10_19"], unidad="líneas", registros_eliminados=0),
        dict(regla="L02", proceso="Espacios laterales", accion="Recortar espacios en año, mes, edad y ubigeo antes de validar",
             afectados=stats["L02_celdas_espacios"], afectados_10_19=0, unidad="celdas", registros_eliminados=0),
        dict(regla="L03", proceso="Año y mes", accion="Validar formato, mes 01–12 y pertenencia a enero 2015–mayo 2026",
             afectados=0, afectados_10_19=0, unidad="fechas inválidas", registros_eliminados=0),
        dict(regla="L04", proceso="Edad materna", accion="Exigir entero y aplicar 10 ≤ edad ≤ 19; edades 0–9 quedan documentadas fuera del alcance",
             afectados=edad_fuera["edad_0"] + edad_fuera["1_9"], afectados_10_19=0, unidad="alertas fuera del rango", registros_eliminados=0),
        dict(regla="L05", proceso="Domicilio desconocido", accion="Conservar -1 como serie ND, sin imputar ni redistribuir",
             afectados=stats["ND_10_19"], afectados_10_19=stats["ND_10_19"], unidad="registros 10–19", registros_eliminados=0),
        dict(regla="L06", proceso="Conservación", accion="Sin filtros clínicos, imputaciones ni deduplicación por atributos",
             afectados=0, afectados_10_19=0, unidad="registros eliminados", registros_eliminados=0),
    ]
    csv_salida(tables / "reporte_limpieza.csv", reglas, list(reglas[0]))
    csv_salida(tables / "auditoria_estructura.csv", audit,
               ["linea_original", "campos_originales", "campos_interpretados", "edad_madre", "codigo_territorial", "periodo", "regla", "accion"])

    conciliacion = []
    for i, per in enumerate(periods):
        dep = sum(r["nacidos_10_19"] for r in panel if r["fecha_mes"][:7] == per)
        conciliacion.append(dict(periodo=per, nacional_10_19=nacional[i]["nacidos_10_19"], territorios_10_19=dep,
                                 desconocido_10_19=nd[i]["nacidos_10_19"],
                                 diferencia_territorial=nacional[i]["nacidos_10_19"] - dep - nd[i]["nacidos_10_19"],
                                 diferencia_grupos=nacional[i]["nacidos_10_19"] - nacional[i]["nacidos_10_14"] - nacional[i]["nacidos_15_19"]))
    csv_salida(tables / "conciliacion_mensual.csv", conciliacion, list(conciliacion[0]))

    suma = lambda rows, k: sum(r[k] for r in rows)
    volumen = [
        dict(etapa="Fuente original", filas=stats["leidos"], columnas=22, nacimientos_representados=stats["leidos"], unidad="registro individual"),
        dict(etapa="Selección de columnas", filas=stats["leidos"], columnas=4, nacimientos_representados=stats["leidos"], unidad="registro con 4 campos"),
        dict(etapa="Selección de población 10–19", filas=stats["seleccionados_10_19"], columnas=4, nacimientos_representados=stats["seleccionados_10_19"], unidad="registro adolescente"),
        dict(etapa="Después de limpiar", filas=stats["seleccionados_10_19"], columnas=4, nacimientos_representados=stats["seleccionados_10_19"], unidad="registro adolescente validado"),
        dict(etapa="Panel departamental", filas=len(panel), columnas=len(CAMPOS), nacimientos_representados=suma(panel, "nacidos_10_19"), unidad="departamento-mes"),
        dict(etapa="Domicilio desconocido (ND)", filas=len(nd), columnas=len(CAMPOS), nacimientos_representados=suma(nd, "nacidos_10_19"), unidad="mes ND"),
        dict(etapa="Serie nacional (PE)", filas=len(nacional), columnas=len(CAMPOS), nacimientos_representados=suma(nacional, "nacidos_10_19"), unidad="mes nacional; no sumar al panel"),
    ]
    csv_salida(tables / "volumen_y_registros_conservados.csv", volumen, list(volumen[0]))

    dic_prep = [
        ["id_serie", "Texto (2)", "Prefijo de IdUbigeoInei; PE y ND en series separadas", "Identifica el ámbito sin perder ceros iniciales."],
        ["departamento", "Texto", "Catálogo territorial integrado", "Nombre del departamento, Callao, PERÚ o domicilio desconocido."],
        ["fecha_mes", "Fecha YYYY-MM-01", "FecNac_Año + FecNac_Mes", "Etiqueta técnica mensual; el día 01 no es la fecha real."],
        ["anio", "Entero", "FecNac_Año", "Año del nacimiento."],
        ["mes", "Entero 1–12", "FecNac_Mes", "Mes del calendario."],
        ["nacidos_10_14", "Entero ≥ 0", "Conteo con 10 ≤ Edad_Madre ≤ 14", "Subgrupo de adolescencia temprana; admite ceros reales."],
        ["nacidos_15_19", "Entero ≥ 0", "Conteo con 15 ≤ Edad_Madre ≤ 19", "Subgrupo de adolescencia tardía."],
        ["nacidos_10_19", "Entero ≥ 0", "nacidos_10_14 + nacidos_15_19", "Variable objetivo del pronóstico."],
        ["total_cnv", "Entero ≥ 0", "Conteo de todas las edades del mismo ámbito y mes", "Denominador integrado para medir la proporción adolescente."],
        ["proporcion_10_19_pct", "Decimal (4)", "100 × nacidos_10_19 / total_cnv", "Peso relativo de la maternidad adolescente en el ámbito."],
    ]
    csv_salida(tables / "diccionario_datos_preparados.csv",
               [dict(zip(["campo", "tipo", "procedencia", "significado"], r)) for r in dic_prep],
               ["campo", "tipo", "procedencia", "significado"])
    dic_ent = [
        ["id_serie", "Texto", "Código territorial (01–25) o PE."],
        ["departamento", "Texto", "Nombre del ámbito."],
        ["corte", "YYYY-MM", "Último mes de historia disponible: mayo del año evaluado."],
        ["fecha_mes", "YYYY-MM-01", "Mes que se pronostica (junio a diciembre)."],
        ["anio", "Entero", "Año del mes pronosticado."],
        ["mes", "Entero 6–12", "Mes del horizonte."],
        ["horizonte", "Entero 1–7", "Paso desde el corte: junio = 1 … diciembre = 7."],
        ["rezago_12", "Entero ≥ 0", "nacidos_10_19 del mismo mes del año anterior; base de REF_12."],
    ]
    csv_salida(tables / "diccionario_entradas_pronostico.csv",
               [dict(zip(["campo", "tipo", "significado"], r)) for r in dic_ent], ["campo", "tipo", "significado"])

    # Proporción adolescente 2025 por departamento (insumo directo para la pregunta de la fase 1)
    prop25 = []
    for c, n in sorted(catalog.items()):
        r25 = [r for r in panel if r["id_serie"] == c and r["anio"] == 2025]
        r24 = [r for r in panel if r["id_serie"] == c and r["anio"] == 2024]
        a25, t25, a24 = suma(r25, "nacidos_10_19"), suma(r25, "total_cnv"), suma(r24, "nacidos_10_19")
        prop25.append(dict(id_serie=c, departamento=n, nacidos_10_19_2024=a24, nacidos_10_19_2025=a25, total_cnv_2025=t25,
                           proporcion_10_19_2025_pct=pct(a25, t25), cambio_2024_2025=a25 - a24))
    csv_salida(tables / "proporcion_departamental_2025.csv", prop25, list(prop25[0]))

    esperado = suma(panel, "nacidos_10_19") + suma(nd, "nacidos_10_19")
    checks = {
        "fuente_identica_a_fase2": digest == ref["sha256"],
        "seleccion_coincide_con_fase2": stats["seleccionados_10_19"] == ref["adolescente"]["registros_10_19"],
        "grupos_suman_10_19": stats["seleccionados_10_14"] + stats["seleccionados_15_19"] == stats["seleccionados_10_19"],
        "territorios_mas_nd_igual_nacional": esperado == suma(nacional, "nacidos_10_19") == stats["seleccionados_10_19"],
        "diferencia_cero_cada_mes": all(r["diferencia_territorial"] == 0 and r["diferencia_grupos"] == 0 for r in conciliacion),
        "denominador_cnv_conservado": suma(panel, "total_cnv") + suma(nd, "total_cnv") == stats["leidos"],
        "panel_regular_25x137": len(panel) == 25 * 137 and len({(r["id_serie"], r["fecha_mes"]) for r in panel}) == len(panel),
        "sin_ceros_en_10_19": ceros["10_19"] == 0,
        "catalogo_y_calendario_unicos": len(catrows) == 25 and len({r["fecha_mes"] for r in calendario}) == 137,
        "conteos_enteros_no_negativos": all(r[k] >= 0 for r in panel + nacional + nd for k in ("nacidos_10_14", "nacidos_15_19", "total_cnv")),
    }
    assert all(checks.values()), checks

    resumen = dict(
        fecha=datetime.now(timezone(timedelta(hours=-5))).date().isoformat(), version_estudio="2026-12-09",
        fuente=source.name, sha256=digest, registros=stats["leidos"], campos_originales=22,
        campos_seleccionados=len(CAMPOS_SELECCIONADOS), variables_seleccionadas=list(CAMPOS_SELECCIONADOS),
        poblacion=dict(registros_10_19=stats["seleccionados_10_19"], registros_10_14=stats["seleccionados_10_14"],
                       registros_15_19=stats["seleccionados_15_19"], fuera_de_alcance=fuera_total,
                       edad_0=edad_fuera["edad_0"], edad_1_9=edad_fuera["1_9"],
                       edad_20_mas=edad_fuera["20_34"] + edad_fuera["35_49"] + edad_fuera["50_mas"]),
        reglas_limpieza=reglas, estructura_reconstruida=stats["L01_reconstruidas"],
        estructura_reconstruida_10_19=stats["L01_reconstruidas_10_19"], espacios_campos_seleccionados=stats["L02_celdas_espacios"],
        registros_excluidos=0, imputaciones=0, deduplicaciones=0,
        conocidos=suma(panel, "nacidos_10_19"), desconocidos=stats["ND_10_19"],
        desconocidos_10_14=stats["ND_10_14"], desconocidos_15_19=stats["ND_15_19"],
        ceros_panel=ceros, filas_panel=len(panel), filas_nacional=len(nacional), filas_desconocidos=len(nd),
        meses=len(periods), campos_preparados=CAMPOS, volumen=volumen, cortes=resumen_cortes,
        conciliacion=conciliacion, proporcion_2025=prop25, verificaciones=checks, correcto=all(checks.values()),
        datos_individuales_exportados=False, duracion_segundos=round(time.monotonic() - begin, 2))
    (out / "resumen_preparacion.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")
    manifest = {str(q.relative_to(out)).replace("\\", "/"): sha(q) for q in sorted(data.rglob("*")) if q.is_file()}
    (out / "manifiesto_datos.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: resumen[k] for k in ("registros", "poblacion", "estructura_reconstruida_10_19", "desconocidos",
                                                "desconocidos_10_14", "desconocidos_15_19", "ceros_panel", "filas_panel",
                                                "correcto", "duracion_segundos")}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--proyecto", type=Path, default=BASE.parent.parent)
    ap.add_argument("--salida", type=Path, default=BASE.parent)
    ap.add_argument("--actualizar", action="store_true")
    a = ap.parse_args()
    preparar(a.proyecto, a.salida, a.actualizar)
