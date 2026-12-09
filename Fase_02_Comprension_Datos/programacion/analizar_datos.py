# -*- coding: utf-8 -*-
"""Perfilado descriptivo integral del CNV y del subconjunto de maternidad adolescente (10–19 años).
No modifica el archivo fuente ni exporta registros individuales limpios (eso corresponde a la Fase 3).

Uso:
  python analizar_datos.py --fuente Datos/Originales/DATOS_ABIERTOS_CNV_31052026.CSV --salida Repeticiones/Fase02_revision
  python analizar_datos.py --actualizar
"""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone, timedelta
import argparse
import csv
import hashlib
import json
import math
import re
import time

BASE = Path(__file__).resolve().parent
DEPARTAMENTOS = dict(zip(
    [f"{i:02}" for i in range(1, 26)],
    [
        "Amazonas", "Áncash", "Apurímac", "Arequipa", "Ayacucho", "Cajamarca", "Callao",
        "Cusco", "Huancavelica", "Huánuco", "Ica", "Junín", "La Libertad", "Lambayeque",
        "Lima", "Loreto", "Madre de Dios", "Moquegua", "Pasco", "Piura", "Puno",
        "San Martín", "Tacna", "Tumbes", "Ucayali",
    ],
))
MISSING = {"", "-1", "IGNORADO"}
NUMERIC = {"FecNac_Año", "FecNac_Mes", "PESO_NACIDO", "TALLA_NACIDO", "DUR_EMB_PARTO", "Edad_Madre"}
ORDINAL = {"Num_embar_madre", "Hijos_vivo_madre", "Hijos_fallec_madre"}
EVALUABLE = NUMERIC | ORDINAL | {"nacmuer_abort_madre", "IdUbigeoInei", "Ipress"}
EXPECTED_SHA256 = "9872da47c0b39e086176ef88cb0b283594f206033f0f8c5f1a82a72aa159705a"


def guardar_csv(path: Path, rows, headers=None):
    rows = list(rows)
    if headers is None:
        headers = list(rows[0]) if rows else []
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=headers)
        w.writeheader()
        w.writerows(rows)


def pct(a, b):
    return 100 * a / b if b else None


def estadisticas(counter: Counter):
    pairs = sorted(counter.items())
    n = sum(counter.values())
    if not n:
        return None

    def rank(k):
        cumulative = 0
        for value, weight in pairs:
            cumulative += weight
            if cumulative > k:
                return value

    def quantile(p):
        h = (n - 1) * p
        lo = math.floor(h)
        hi = math.ceil(h)
        return rank(lo) + (h - lo) * (rank(hi) - rank(lo))

    q1, med, q3 = [quantile(p) for p in (0.25, 0.5, 0.75)]
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    inside = [v for v, _ in pairs if lower <= v <= upper]
    out = sum(c for v, c in pairs if v < lower or v > upper)
    mean = sum(v * c for v, c in pairs) / n
    return dict(
        n=n,
        media=mean,
        minimo=pairs[0][0],
        q1=q1,
        mediana=med,
        q3=q3,
        maximo=pairs[-1][0],
        iqr=iqr,
        limite_inferior=lower,
        limite_superior=upper,
        bigote_inferior=min(inside),
        bigote_superior=max(inside),
        alertas_iqr=out,
        porcentaje_alertas=pct(out, n),
        desviacion=math.sqrt(sum(c * (v - mean) ** 2 for v, c in pairs) / n),
    )


def resumir_calidad_y_numericas(header, freq_list, total_n, guardar_frecuencias=False):
    quality = []
    numeric = {}
    allfreq = []
    for name, c in zip(header, freq_list):
        normalized = Counter()
        for raw, count in c.items():
            normalized[raw.strip()] += count
        empty = normalized[""]
        minus = normalized["-1"]
        ignored = sum(v for k, v in normalized.items() if k.upper() == "IGNORADO")
        missing = empty + minus + ignored
        spaces = sum(v for k, v in c.items() if k != k.strip())
        invalid = 0
        for value, count in normalized.items():
            if guardar_frecuencias:
                allfreq.append(dict(variable=name, valor=value, frecuencia=count, porcentaje=pct(count, total_n)))
            if value == "" or value == "-1" or value.upper() == "IGNORADO":
                continue
            valid = True
            if name in NUMERIC:
                try:
                    valid = math.isfinite(float(value)) and (name == "TALLA_NACIDO" or float(value).is_integer())
                except ValueError:
                    valid = False
            elif name in ORDINAL:
                valid = value in {"1", "2", "3", "4", ">=5"}
            elif name == "nacmuer_abort_madre":
                valid = value.upper() in {"NINGUNO", "11 A MAS", "11 A MÁS"} | {str(i) for i in range(1, 11)}
            elif name == "IdUbigeoInei":
                valid = bool(re.fullmatch(r"\d{6}", value)) and value[:2] in DEPARTAMENTOS
            elif name == "Ipress":
                valid = bool(re.fullmatch(r"\d{1,6}", value))
            if not valid:
                invalid += count
        quality.append(dict(
            variable=name,
            distintos_originales=len(c),
            distintos_interpretados=len(normalized),
            vacios=empty,
            menos_uno=minus,
            ignorado=ignored,
            sin_informacion=missing,
            porcentaje_sin_informacion=pct(missing, total_n),
            completitud_pct=pct(total_n - missing, total_n),
            espacios_laterales=spaces,
            errores_formato_regla=invalid if name in EVALUABLE else None,
            validos_formales_no_missing_pct=pct(total_n - missing - invalid, total_n - missing) if (name in EVALUABLE and total_n > missing) else None,
        ))
        if name in {"PESO_NACIDO", "TALLA_NACIDO", "DUR_EMB_PARTO", "Edad_Madre"}:
            numbers = Counter()
            for k, v in normalized.items():
                if k.upper() not in MISSING:
                    numbers[float(k)] += v
            numeric[name] = estadisticas(numbers)
    return quality, numeric, allfreq


def calcular_indice_estacional(monthly_map, years_list):
    annual_totals = {y: sum(monthly_map[f"{y}-{m:02}"] for m in range(1, 13)) for y in years_list}
    season = []
    for month in range(1, 13):
        vals = [100 * monthly_map[f"{year}-{month:02}"] / (annual_totals[year] / 12) for year in years_list]
        st = estadisticas(Counter(vals))
        season.append(dict(
            mes=month,
            media_indice=st["media"],
            mediana=st["mediana"],
            q1=st["q1"],
            q3=st["q3"],
            n_anios=len(vals),
        ))
    return season


def analizar(source: Path, out: Path, actualizar: bool = False):
    out = Path(out).resolve()
    if out.exists() and not actualizar:
        raise FileExistsError(
            "La carpeta de salida ya existe. Indica --salida con una carpeta nueva o usa --actualizar para regenerar en sitio."
        )
    begin = time.monotonic()
    out.mkdir(parents=True, exist_ok=True)
    tables = out / "tablas"
    tables.mkdir(exist_ok=True)

    counts = Counter()
    monthly = Counter()
    territory = Counter()
    unknown = Counter()

    # Contadores específicos de maternidad adolescente (10–19, desglosado en 10–14 y 15–19)
    age_exact = Counter()
    adol_monthly = Counter()       # (grupo, periodo) -> conteo, donde grupo in {'10_14','15_19','10_19'}
    adol_territory = Counter()     # (codigo_o_ND, periodo, grupo) -> conteo
    anomalies = []

    digest = hashlib.sha256()
    with source.open("rb") as stream:
        raw = stream.readline()
        digest.update(raw)
        header = raw.decode("utf-8-sig").rstrip("\r\n").split(";")
        assert len(header) == 22 and header[8] == "Edad_Madre" and header[11] == "DESC_OCUPACION" and header[17] == "IdUbigeoInei"
        freq_all = [Counter() for _ in header]
        freq_adol = [Counter() for _ in header]

        for physical, raw in enumerate(stream, 2):
            digest.update(raw)
            line = raw.decode("utf-8").rstrip("\r\n")
            if not line:
                counts["lineas_vacias"] += 1
                continue
            counts["registros"] += 1
            parts = line.split(";")
            had_anomaly = False
            orig_len = len(parts)
            if orig_len != 22:
                candidate = parts[:11] + [";".join(parts[11:-10])] + parts[-10:]
                safe = (
                    orig_len > 22
                    and len(candidate) == 22
                    and re.fullmatch(r"\d{4}", candidate[0])
                    and all(re.fullmatch(r"(?:-1|>=5|\d+)", candidate[j].strip()) for j in (12, 13, 14))
                    and re.fullmatch(r"(?:\d{6}|-1)", candidate[17].strip())
                    and candidate[19].strip() in (
                        "ESTABLECIMIENTO DE SALUD", "DOMICILIO", "OTRO",
                        "CENTRO DE TRABAJO", "VIA PUBLICA", "IGNORADO",
                    )
                )
                if not safe:
                    raise ValueError(f"Línea {physical}: estructura no interpretable.")
                had_anomaly = True
                parts = candidate

            for c, v in zip(freq_all, parts):
                c[v] += 1

            edad_str = parts[8].strip()
            edad_val = int(edad_str)
            age_exact[edad_val] += 1
            es_adolescente = 10 <= edad_val <= 19

            if had_anomaly:
                anomalies.append(dict(
                    linea=physical,
                    campos_originales=orig_len,
                    campo="DESC_OCUPACION",
                    edad_madre=edad_val,
                    en_10_19=es_adolescente,
                ))
                if es_adolescente:
                    counts["anomalias_en_10_19"] += 1

            y, m, geo = parts[0].strip(), parts[1].strip(), parts[17].strip()
            if re.fullmatch(r"\d{4}", y) and re.fullmatch(r"\d{2}", m) and 1 <= int(m) <= 12 and "2015" <= y <= "2026" and (int(y), int(m)) <= (2026, 5):
                period = f"{y}-{m}"
                monthly[period] += 1
                if re.fullmatch(r"\d{6}", geo) and geo[:2] in DEPARTAMENTOS:
                    dep_code = geo[:2]
                    territory[(dep_code, period)] += 1
                else:
                    dep_code = "ND"
                    unknown[period] += 1

                if es_adolescente:
                    counts["registros_10_19"] += 1
                    for c_ad, v in zip(freq_adol, parts):
                        c_ad[v] += 1
                    grp = "10_14" if edad_val <= 14 else "15_19"
                    counts[f"registros_{grp}"] += 1
                    adol_monthly[(grp, period)] += 1
                    adol_monthly[("10_19", period)] += 1
                    adol_territory[(dep_code, period, grp)] += 1
                    adol_territory[(dep_code, period, "10_19")] += 1
                    if dep_code == "ND":
                        counts["desconocido_10_19"] += 1
                        counts[f"desconocido_{grp}"] += 1
            else:
                counts["fecha_invalida"] += 1

            if counts["registros"] % 1_000_000 == 0:
                print(f"Perfilados {counts['registros']:,} registros...", flush=True)

    n = counts["registros"]
    n_adol = counts["registros_10_19"]
    sha_hex = digest.hexdigest()

    quality, numeric, allfreq = resumir_calidad_y_numericas(header, freq_all, n, guardar_frecuencias=True)
    quality_adol, numeric_adol, _ = resumir_calidad_y_numericas(header, freq_adol, n_adol, guardar_frecuencias=False)

    periods = sorted(monthly)
    annual = Counter()
    for period, count in monthly.items():
        annual[period[:4]] += count

    # Series generales heredadas (para compatibilidad con ejecutar_fases.py y Fase 3)
    years_2015_2023 = [str(y) for y in range(2015, 2024)]
    training_periods = [p for p in periods if p <= "2023-12"]
    season_general = calcular_indice_estacional(monthly, years_2015_2023)

    departments = []
    for code, name in DEPARTAMENTOS.items():
        observed = [p for p in periods if (code, p) in territory]
        total = sum(territory[(code, p)] for p in periods)
        train = sum(territory[(code, p)] for p in training_periods)
        departments.append(dict(
            codigo=code,
            departamento=name,
            registros=total,
            porcentaje_total=pct(total, n),
            meses_observados=len(observed),
            meses_esperados=len(periods),
            meses_ausentes=len(periods) - len(observed),
            registros_entrenamiento=train,
            participacion_entrenamiento_pct=pct(train, sum(monthly[p] - unknown[p] for p in training_periods)),
        ))

    annual_rows = [
        dict(
            anio=y,
            registros=annual[y],
            meses=sum(p.startswith(y) for p in periods),
            variacion_pct=pct(annual[y] - annual[str(int(y) - 1)], annual[str(int(y) - 1)]) if y not in ("2015", "2026") else "",
        )
        for y in sorted(annual)
    ]

    monthly_rows = [
        dict(
            periodo=p,
            registros=monthly[p],
            domicilio_desconocido=unknown[p],
            porcentaje_desconocido=pct(unknown[p], monthly[p]),
            variacion_interanual_pct=pct(monthly[p] - monthly.get(f"{int(p[:4]) - 1}{p[4:]}", 0), monthly.get(f"{int(p[:4]) - 1}{p[4:]}", 0))
            if int(p[:4]) > 2015 else "",
        )
        for p in periods
    ]

    # ==========================================================================
    # RESÚMENES ESPECÍFICOS DE MATERNIDAD ADOLESCENTE (10–14, 15–19 y 10–19)
    # ==========================================================================

    adol_annual_map = {grp: Counter() for grp in ("10_14", "15_19", "10_19")}
    adol_unknown_annual = Counter()
    for p in periods:
        yr = p[:4]
        for grp in ("10_14", "15_19", "10_19"):
            adol_annual_map[grp][yr] += adol_monthly[(grp, p)]
        adol_unknown_annual[yr] += adol_territory[("ND", p, "10_19")]

    adol_annual_rows = []
    for y in sorted(annual):
        c1014 = adol_annual_map["10_14"][y]
        c1519 = adol_annual_map["15_19"][y]
        c1019 = adol_annual_map["10_19"][y]
        prev_y = str(int(y) - 1)
        adol_annual_rows.append(dict(
            anio=y,
            meses=sum(p.startswith(y) for p in periods),
            total_cnv=annual[y],
            nacidos_10_14=c1014,
            nacidos_15_19=c1519,
            nacidos_10_19=c1019,
            proporcion_10_19_sobre_cnv_pct=pct(c1019, annual[y]),
            participacion_10_14_en_adol_pct=pct(c1014, c1019),
            participacion_15_19_en_adol_pct=pct(c1519, c1019),
            variacion_anual_10_19_pct=pct(c1019 - adol_annual_map["10_19"][prev_y], adol_annual_map["10_19"][prev_y]) if y not in ("2015", "2026") else "",
            domicilio_desconocido_10_19=adol_unknown_annual[y],
        ))

    adol_monthly_rows = []
    for p in periods:
        c1014 = adol_monthly[("10_14", p)]
        c1519 = adol_monthly[("15_19", p)]
        c1019 = adol_monthly[("10_19", p)]
        nd_m = adol_territory[("ND", p, "10_19")]
        adol_monthly_rows.append(dict(
            periodo=p,
            total_cnv=monthly[p],
            nacidos_10_14=c1014,
            nacidos_15_19=c1519,
            nacidos_10_19=c1019,
            proporcion_10_19_pct=pct(c1019, monthly[p]),
            domicilio_desconocido_10_19=nd_m,
        ))

    # Perfil estacional mensual de 10–19 en años previos a la ventana de evaluación (2015–2020, 6 años sin tocar 2021–2025)
    # y también en los años completos 2015–2025 para contraste descriptivo
    adol_1019_by_month = {p: adol_monthly[("10_19", p)] for p in periods}
    season_adol_2015_2020 = calcular_indice_estacional(adol_1019_by_month, [str(y) for y in range(2015, 2021)])
    season_adol_2015_2025 = calcular_indice_estacional(adol_1019_by_month, [str(y) for y in range(2015, 2026)])

    # Tabla territorial adolescente (25 departamentos + ND)
    n_adol_identificados = n_adol - counts["desconocido_10_19"]
    adol_territorial_rows = []
    for code, name in list(DEPARTAMENTOS.items()) + [("ND", "Domicilio desconocido")]:
        tot_cnv_dep = sum(territory[(code, p)] for p in periods) if code != "ND" else sum(unknown[p] for p in periods)
        t1014 = sum(adol_territory[(code, p, "10_14")] for p in periods)
        t1519 = sum(adol_territory[(code, p, "15_19")] for p in periods)
        t1019 = sum(adol_territory[(code, p, "10_19")] for p in periods)

        cnv_2025_dep = (
            sum(territory[(code, f"2025-{m:02}")] for m in range(1, 13))
            if code != "ND"
            else sum(unknown[f"2025-{m:02}"] for m in range(1, 13))
        )
        y2024 = sum(adol_territory[(code, f"2024-{m:02}", "10_19")] for m in range(1, 13))
        y2025 = sum(adol_territory[(code, f"2025-{m:02}", "10_19")] for m in range(1, 13))
        y2025_1014 = sum(adol_territory[(code, f"2025-{m:02}", "10_14")] for m in range(1, 13))
        y2025_1519 = sum(adol_territory[(code, f"2025-{m:02}", "15_19")] for m in range(1, 13))
        em2025 = sum(adol_territory[(code, f"2025-{m:02}", "10_19")] for m in range(1, 6))
        em2026 = sum(adol_territory[(code, f"2026-{m:02}", "10_19")] for m in range(1, 6))

        ceros_1014 = sum(1 for p in periods if adol_territory[(code, p, "10_14")] == 0)
        ceros_1519 = sum(1 for p in periods if adol_territory[(code, p, "15_19")] == 0)
        ceros_1019 = sum(1 for p in periods if adol_territory[(code, p, "10_19")] == 0)

        adol_territorial_rows.append(dict(
            codigo=code,
            departamento=name,
            total_cnv=tot_cnv_dep,
            nacidos_10_14=t1014,
            nacidos_15_19=t1519,
            nacidos_10_19=t1019,
            proporcion_adolescente_total_pct=pct(t1019, tot_cnv_dep),
            participacion_nacional_identificada_pct=pct(t1019, n_adol_identificados) if code != "ND" else "",
            anio_2024_10_19=y2024,
            anio_2025_10_14=y2025_1014,
            anio_2025_15_19=y2025_1519,
            anio_2025_10_19=y2025,
            cambio_2024_2025=y2025 - y2024,
            variacion_2024_2025_pct=pct(y2025 - y2024, y2024),
            proporcion_adolescente_2025_pct=pct(y2025, cnv_2025_dep),
            ene_may_2025_10_19=em2025,
            ene_may_2026_10_19=em2026,
            cambio_ene_may_2025_2026=em2026 - em2025,
            meses_cero_10_14=ceros_1014,
            meses_cero_15_19=ceros_1519,
            meses_cero_10_19=ceros_1019,
        ))

    # Distribución por tramos de edad materna en toda la fuente
    age_groups = [
        ("Edad 0 (alerta)", sum(v for k, v in age_exact.items() if k == 0)),
        ("1–9 años (alerta)", sum(v for k, v in age_exact.items() if 1 <= k <= 9)),
        ("10–14 años (adolescencia temprana)", sum(v for k, v in age_exact.items() if 10 <= k <= 14)),
        ("15–19 años (adolescencia tardía)", sum(v for k, v in age_exact.items() if 15 <= k <= 19)),
        ("20–34 años", sum(v for k, v in age_exact.items() if 20 <= k <= 34)),
        ("35–49 años", sum(v for k, v in age_exact.items() if 35 <= k <= 49)),
        ("50 años a más", sum(v for k, v in age_exact.items() if k >= 50)),
    ]
    age_group_rows = [
        dict(tramo_edad=lbl, registros=cnt, porcentaje_cnv=pct(cnt, n))
        for lbl, cnt in age_groups
    ]

    # Guardar todas las tablas CSV
    guardar_csv(tables / "calidad_por_variable.csv", quality)
    guardar_csv(tables / "calidad_adolescente_10_19.csv", quality_adol)
    guardar_csv(tables / "frecuencias_variables.csv", allfreq)
    guardar_csv(tables / "resumen_mensual.csv", monthly_rows)
    guardar_csv(tables / "resumen_anual.csv", annual_rows)
    guardar_csv(tables / "cobertura_territorial.csv", departments)
    guardar_csv(tables / "perfil_mensual_entrenamiento.csv", season_general)
    guardar_csv(tables / "estadisticas_numericas.csv", [dict(variable=k, **v) for k, v in numeric.items()])
    guardar_csv(tables / "estadisticas_numericas_adolescente.csv", [dict(variable=k, **v) for k, v in numeric_adol.items()])
    guardar_csv(tables / "incidencias_estructura.csv", anomalies, ["linea", "campos_originales", "campo", "edad_madre", "en_10_19"])
    guardar_csv(tables / "resumen_anual_adolescente.csv", adol_annual_rows)
    guardar_csv(tables / "resumen_mensual_adolescente.csv", adol_monthly_rows)
    guardar_csv(tables / "cobertura_territorial_adolescente.csv", adol_territorial_rows)
    guardar_csv(tables / "perfil_mensual_adolescente.csv", season_adol_2015_2020)
    guardar_csv(tables / "distribucion_edad_materna.csv", age_group_rows)

    meta = json.loads((BASE / "metadatos_variables.json").read_text(encoding="utf-8"))
    assert [m["campo"] for m in meta] == header
    dictrows = []
    for m_item, q, qa in zip(meta, quality, quality_adol):
        dictrows.append(dict(
            variable=m_item["campo"],
            tipo_oficial=m_item["tipo_diccionario_oficial"],
            tipo_analitico=m_item["tipo_analitico"],
            definicion=m_item["definicion"],
            dominio=m_item["dominio_y_tratamiento"],
            papel=m_item["papel"],
            distintos=q["distintos_interpretados"],
            sin_informacion_cnv=q["sin_informacion"],
            porcentaje_sin_informacion_cnv=q["porcentaje_sin_informacion"],
            sin_informacion_10_19=qa["sin_informacion"],
            porcentaje_sin_informacion_10_19=qa["porcentaje_sin_informacion"],
        ))
    guardar_csv(tables / "diccionario_datos.csv", dictrows)

    valid_geo = sum(r["registros"] for r in departments)
    checks = {
        "sha256_coincide": sha_hex == EXPECTED_SHA256,
        "22_columnas_documentadas": len(header) == len(dictrows) == 22,
        "frecuencias_cada_columna_coinciden": all(sum(c.values()) == n for c in freq_all),
        "conteo_anual_coincide": sum(annual.values()) == n,
        "conteo_mensual_coincide": sum(monthly.values()) == n,
        "territorios_mas_desconocidos_coinciden": valid_geo + sum(unknown.values()) == n,
        "meses_consecutivos": len(periods) == (int(periods[-1][:4]) - int(periods[0][:4])) * 12 + int(periods[-1][5:]) - int(periods[0][5:]) + 1,
        "fechas_dentro_del_corte": counts["fecha_invalida"] == 0,
        "completitud_dentro_de_limites": all(0 <= q["sin_informacion"] <= n and 0 <= q["completitud_pct"] <= 100 for q in quality),
        "conciliacion_adolescente_grupos": counts["registros_10_14"] + counts["registros_15_19"] == n_adol,
        "conciliacion_adolescente_territorios": sum(r["nacidos_10_19"] for r in adol_territorial_rows) == n_adol,
        "conciliacion_tramos_edad_cnv": sum(r["registros"] for r in age_group_rows) == n,
        "sin_conteos_negativos": all(v >= 0 for v in monthly.values()),
    }
    assert all(checks.values()), checks

    adolescente_summary = dict(
        registros_10_19=n_adol,
        registros_10_14=counts["registros_10_14"],
        registros_15_19=counts["registros_15_19"],
        proporcion_cnv_pct=pct(n_adol, n),
        territorio_identificado_10_19=n_adol_identificados,
        territorio_desconocido_10_19=counts["desconocido_10_19"],
        territorio_desconocido_10_14=counts["desconocido_10_14"],
        territorio_desconocido_15_19=counts["desconocido_15_19"],
        anomalias_estructura_en_10_19=counts["anomalias_en_10_19"],
        tramos_edad_cnv=age_group_rows,
        anual=adol_annual_rows,
        mensual=adol_monthly_rows,
        territorios=adol_territorial_rows,
        perfil_mensual_2015_2020=season_adol_2015_2020,
        perfil_mensual_2015_2025=season_adol_2015_2025,
        calidad_10_19=quality_adol,
        estadisticas_10_19=numeric_adol,
    )

    result = dict(
        fecha_revision=datetime.now(timezone(timedelta(hours=-5))).date().isoformat(),
        version_estudio="2026-12-09",
        fuente=source.name,
        bytes=source.stat().st_size,
        sha256=sha_hex,
        registros=n,
        variables=header,
        meses=len(periods),
        primer_mes=periods[0],
        ultimo_mes=periods[-1],
        anomalias_estructura=len(anomalies),
        lineas_vacias=counts["lineas_vacias"],
        fechas_invalidas=counts["fecha_invalida"],
        territorio_identificado=valid_geo,
        territorio_desconocido=sum(unknown.values()),
        celdas=n * 22,
        calidad=quality,
        estadisticas=numeric,
        departamentos=departments,
        anual=annual_rows,
        mensual=monthly_rows,
        perfil_mensual=season_general,
        adolescente=adolescente_summary,
        verificaciones=checks,
        correcto=all(checks.values()),
        duracion_segundos=round(time.monotonic() - begin, 2),
    )
    (out / "perfil_datos.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "registros_cnv": n,
        "registros_10_19": n_adol,
        "registros_10_14": counts["registros_10_14"],
        "registros_15_19": counts["registros_15_19"],
        "desconocido_10_19": counts["desconocido_10_19"],
        "anomalias_cnv": len(anomalies),
        "anomalias_en_10_19": counts["anomalias_en_10_19"],
        "duracion_segundos": result["duracion_segundos"],
        "correcto": result["correcto"],
    }, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fuente", type=Path, default=BASE.parent.parent / "Datos/Originales/DATOS_ABIERTOS_CNV_31052026.CSV")
    parser.add_argument("--salida", type=Path, default=BASE.parent)
    parser.add_argument("--actualizar", action="store_true", help="Permite regenerar tablas y perfil_datos.json en una carpeta existente.")
    args = parser.parse_args()
    analizar(args.fuente, args.salida, actualizar=args.actualizar)
