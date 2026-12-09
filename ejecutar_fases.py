"""Recorrido técnico de CRISP-DM: evidencias, tablas y reproducción de modelos."""
import argparse
import csv
import gzip
import hashlib
import html
import json
import math
import pickle
import statistics
import sys
import textwrap
import time
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PHASES = {
    1: "Comprensión del negocio", 2: "Comprensión de los datos",
    3: "Preparación de los datos", 4: "Modelado",
    5: "Evaluación", 6: "Despliegue",
}


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def same_series(row, selection):
    return (row["nivel"], row["id_serie"]) == (selection["nivel"], selection["id_serie"])


def number(value):
    return None if value in ("", None) else float(value)


def display(value):
    if value is None or value == "":
        return "ND"
    if isinstance(value, bool):
        return "Sí" if value else "No"
    if isinstance(value, int):
        return f"{value:,}".replace(",", " ")
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("No se permiten valores numéricos no finitos.")
        if value != 0 and abs(value) < 0.001:
            return f"{value:.3g}"
        return f"{value:,.3f}".replace(",", " ").replace(".", ",")
    return str(value)


def console_table(headers, rows, limit=12):
    shown = rows
    if limit and len(rows) > limit:
        shown = rows[:limit // 2] + rows[-(limit - limit // 2):]
    cells = [[display(v) for v in row] for row in shown]
    widths = [min(44, max(len(str(h)), *(len(r[i]) for r in cells))) if cells else len(str(h))
              for i, h in enumerate(headers)]
    while sum(widths) + 3 * (len(widths) - 1) > 120:
        i = max(range(len(widths)), key=lambda k: widths[k])
        if widths[i] <= 9:
            break
        widths[i] -= 1

    def line(row):
        wrapped = [textwrap.wrap(str(v), width=w, break_long_words=True) or [""]
                   for v, w in zip(row, widths)]
        for n in range(max(map(len, wrapped))):
            print(" | ".join((v[n] if n < len(v) else "").ljust(w)
                             for v, w in zip(wrapped, widths)), flush=True)

    line(headers)
    print("-+-".join("-" * w for w in widths), flush=True)
    for row in cells:
        line(row)
    if len(shown) < len(rows):
        print(f"Vista: primeros/últimos {len(shown)} de {len(rows)} registros; CSV e informe completos.", flush=True)


class Data:
    def __init__(self, root):
        self.root = Path(root)
        self.cache = {}
        self.sources = {}

    def read(self, relative):
        if relative not in self.cache:
            p = self.root / relative
            raw = p.read_bytes()
            self.sources[relative] = {"sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}
            if p.suffix == ".json":
                value = json.loads(raw.decode("utf-8-sig"))
            elif p.suffix == ".csv":
                import io
                value = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))
            else:
                value = raw
            self.cache[relative] = value
        return self.cache[relative]


class Report:
    def __init__(self, selection, data, pause=False):
        self.selection = selection
        self.data = data
        self.pause = pause
        self.phase = 0
        self.tables = []
        self.started = time.monotonic()
        self.notes = []

    def heading(self, phase):
        if self.pause and phase > 1:
            input("\nPulsa Enter para avanzar. ")
        self.phase = phase
        print("\n" + "=" * 88, flush=True)
        print(f"[{phase}/6] {PHASES[phase].upper()} | {self.selection['departamento']}", flush=True)
        print("=" * 88, flush=True)

    def note(self, text):
        self.notes.append({"fase": self.phase, "texto": text})
        print(textwrap.fill(text, width=120), flush=True)

    def table(self, key, title, headers, rows, method, source, limit=12):
        rows = [list(row) for row in rows]
        if any(len(row) != len(headers) for row in rows):
            raise ValueError("Número de columnas incorrecto en " + key)
        if key in {t["id"] for t in self.tables}:
            raise ValueError("Identificador de tabla duplicado.")
        self.tables.append(dict(id=key, fase=self.phase, titulo=title, columnas=list(headers),
                                filas=rows, metodo=method, fuente=source))
        print("\n" + title, flush=True)
        print("Método: " + method, flush=True)
        console_table(headers, rows, limit)

    def export(self, output):
        output = Path(output).resolve()
        root = self.data.root.resolve()
        if output == root or (root in output.parents and root / "Repeticiones" not in output.parents):
            raise ValueError("Dentro del proyecto, utiliza una subcarpeta nueva de Repeticiones.")
        if output.exists():
            raise FileExistsError("La carpeta de salida ya existe; elige otra para conservar sus archivos.")
        output.mkdir(parents=True, exist_ok=False)
        for table in self.tables:
            with (output / (table["id"] + ".csv")).open("w", encoding="utf-8-sig", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(table["columnas"])
                writer.writerows(table["filas"])
        metadata = dict(version=2, territorio=self.selection["departamento"], id_serie=self.selection["id_serie"],
                        nivel=self.selection["nivel"], corte="2026-05",
                        creado=datetime.now().astimezone().isoformat(),
                        segundos=round(time.monotonic() - self.started, 3),
                        fases=6, tablas=len(self.tables), reentrenamiento=False,
                        origen_evidencias="Productos entregados; se recalculan controles y métricas, y se reproducen modelos.",
                        insumos=self.data.sources, notas=self.notes,
                        catalogo_tablas=[{k: v for k, v in t.items() if k != "filas"} for t in self.tables])
        (output / "ejecucion.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")
        esc = html.escape
        body = [f"<h1>Recorrido técnico CRISP-DM · {esc(self.selection['departamento'])}</h1>",
                "<p>Corte: mayo de 2026 · Evidencias conservadas y cálculos de esta consulta · Sin reentrenamiento.</p>",
                "<nav>" + " · ".join(f'<a href="#fase{n}">{n}. {esc(name)}</a>' for n, name in PHASES.items()) + "</nav>"]
        plain = [f"RECORRIDO TÉCNICO CRISP-DM | {self.selection['departamento']}"]
        for n, name in PHASES.items():
            body.append(f'<h2 id="fase{n}">{n}. {esc(name)}</h2>')
            plain.extend(["", f"{n}. {name}"])
            for note in self.notes:
                if note["fase"] == n:
                    body.append("<p>" + esc(note["texto"]) + "</p>")
                    plain.append(note["texto"])
            for table in [t for t in self.tables if t["fase"] == n]:
                body.extend([f"<h3>{esc(table['titulo'])}</h3>",
                             f"<p><b>Método:</b> {esc(table['metodo'])}</p>",
                             f'<p class="source">Fuente: {esc(table["fuente"])} · <a href="{table["id"]}.csv">Descargar CSV ({len(table["filas"])} filas)</a></p>',
                             '<div class="scroll"><table><thead><tr>' + "".join("<th>" + esc(x) + "</th>" for x in table["columnas"]) + "</tr></thead><tbody>"])
                plain.extend(["", table["titulo"], "Método: " + table["metodo"], "Fuente: " + table["fuente"],
                              "\t".join(table["columnas"])])
                for row in table["filas"]:
                    body.append("<tr>" + "".join("<td>" + esc(display(x)) + "</td>" for x in row) + "</tr>")
                    plain.append("\t".join(display(x) for x in row))
                body.append("</tbody></table></div>")
        style = "body{font:15px Calibri,Arial,sans-serif;margin:30px auto;max-width:1300px;padding:0 20px;color:#183244}h1,h2{color:#075b50}h2{border-top:3px solid #168b78;padding-top:20px}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border:1px solid #cad8de;padding:7px;text-align:left;vertical-align:top}th{background:#e6f2ef;position:sticky;top:0}tr:nth-child(even){background:#f6f9fa}.scroll{overflow-x:auto;max-height:620px}.source{font-size:12px;color:#52636b}nav{padding:16px;background:#eef5f4}a{color:#086658}@media print{.scroll{max-height:none;overflow:visible}th{position:static}h2{break-before:page}}"
        document = '<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Recorrido CRISP-DM</title><style>' + style + "</style><body>" + "\n".join(body) + "</body></html>"
        (output / "informe.html").write_text(document, encoding="utf-8")
        (output / "resumen.txt").write_text("\n".join(plain) + "\n", encoding="utf-8")
        products = [{"archivo": p.name, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size}
                    for p in sorted(output.iterdir()) if p.is_file()]
        (output / "manifiesto_salida.json").write_text(json.dumps(products, ensure_ascii=False, indent=2), encoding="utf-8")
        return output


def phase1(report):
    report.heading(1)
    report.table("f01_proposito", "Propósito y configuración del proyecto", ("Elemento", "Valor"), [
        ("Ámbito", report.selection["departamento"]), ("Unidad", "Territorio-mes por domicilio materno"),
        ("Objetivo", "Nacidos vivos registrados de madres de 10 a 19 años cumplidos al parto"),
        ("Edad", "Desglose descriptivo 10–14 y 15–19; pronóstico conjunto de 10–19"),
        ("Frecuencia / ciclo", "Mensual / 12 meses"), ("Horizonte", "Junio–diciembre desde el cierre de mayo"),
        ("Cobertura", "24 departamentos y el Callao; domicilio desconocido separado"),
        ("Candidatos", "6 ETS, 8 SARIMA y REF_12"),
        ("Selección", "Menor suma de errores absolutos del total junio–diciembre en los dos cortes previos"),
        ("Evaluación", "Cortes de mayo de 2021–2025; 125 casos territoriales"),
        ("Cierre 2026", "Registros de enero–mayo más pronóstico de junio–diciembre"),
        ("Éxito predictivo", "WAPE conjunto de junio–diciembre menor que REF_12")],
        "Delimitación y diseño de evaluación", "Informe de fase 1 y Piloto_10_19")
    report.table("f01_roles", "Responsables", ("Integrante", "Rol"),
                 [("Gersael Rojas Quijano", "Gestor y programador"), ("Mayerling Dayana Pancca Ccalla", "Analista")],
                 "Distribución del trabajo acordada", "Informe de fase 1")
    report.note("El uso previsto es revisar en mayo la programación regional de consejería y seguimiento posparto. El CNV cuenta nacidos vivos por domicilio materno.")


def phase2(report):
    report.heading(2)
    data = report.data
    p = data.read("Fase_02_Comprension_Datos/perfil_datos.json")
    ad = p.get("adolescente", {})
    report.table("f02_volumen", "Fuente general y población adolescente (10–19 años)", ("Indicador", "Valor"), [
        ("Registros totales CNV", p["registros"]), ("Columnas", len(p["variables"])), ("Celdas", p["celdas"]),
        ("Tamaño MiB", p["bytes"] / 1024 ** 2), ("Primer / último mes", p["primer_mes"] + " / " + p["ultimo_mes"]),
        ("Meses", p["meses"]), ("Nacidos madres 10–19 años", ad.get("registros_10_19")),
        ("Subgrupo 10–14 años", ad.get("registros_10_14")), ("Subgrupo 15–19 años", ad.get("registros_15_19")),
        ("Domicilio identificado (10–19)", ad.get("territorio_identificado_10_19")),
        ("Domicilio desconocido (10–19)", ad.get("territorio_desconocido_10_19")),
        ("Anomalías de estructura (CNV / 10–19)", f'{p["anomalias_estructura"]} / {ad.get("anomalias_estructura_en_10_19", 0)}')],
        "Perfilado exhaustivo guardado de la fuente y subconjunto adolescente", "Fase_02_Comprension_Datos/perfil_datos.json")
    quality = ad.get("calidad_10_19", p["calidad"])
    report.table("f02_calidad", "Calidad por variable en madres de 10–19 años (22 columnas)",
                 ("Variable", "Sin info. 10–19", "Completitud %", "Espacios", "Formato inválido"),
                 [(r["variable"], r["sin_informacion"], r["completitud_pct"], r["espacios_laterales"],
                   r["errores_formato_regla"]) for r in quality],
                 "Completitud=100*(1-sin información/n_10_19); formato solo donde hay regla", "perfil_datos.json: adolescente.calidad_10_19", limit=22)
    anual_adol = ad.get("anual", [])
    if anual_adol:
        report.table("f02_evolucion_anual", "Exploración nacional anual en maternidad adolescente",
                     ("Año", "Meses", "10–14", "15–19", "Total 10–19", "% sobre CNV", "Var. 10–19 %"),
                     [(r["anio"], r["meses"], r["nacidos_10_14"], r["nacidos_15_19"], r["nacidos_10_19"],
                       r["proporcion_10_19_sobre_cnv_pct"], number(r["variacion_anual_10_19_pct"])) for r in anual_adol],
                     "Suma anual por subgrupo y variación de 10–19 sobre año previo; 2026 parcial de 5 meses",
                     "perfil_datos.json: adolescente.anual", limit=12)
    season_adol = ad.get("perfil_mensual_2015_2020", p["perfil_mensual"])
    report.table("f02_patron_anual", "Patrón mensual relativo en madres de 10–19 años (2015–2020)",
                 ("Mes", "Índice medio", "Mediana", "Años"),
                 [(r["mes"], r["media_indice"], r["mediana"], r["n_anios"]) for r in season_adol],
                 "Índice mensual relativo al promedio anual de 10–19; base=100; preevaluación 2015–2020",
                 "perfil_datos.json: adolescente.perfil_mensual_2015_2020", limit=12)
    report.note("ND: sin dato o regla no aplicable; no significa cero. Las alertas IQR son diagnósticos exploratorios y no eliminan nacimientos.")
    return p


def phase3(report, profile):
    report.heading(3)
    d = report.data
    prefix = "Fase_03_Preparacion_Datos/"
    summary = d.read(prefix + "resumen_preparacion.json")
    if summary["registros"] != profile["registros"] or summary["sha256"] != profile["sha256"]:
        raise ValueError("La preparación y el perfil no corresponden a la misma fuente.")
    rules = summary["reglas_limpieza"]
    report.table("f03_limpieza", "Limpieza aplicada y registros conservados",
                 ("Regla", "Proceso", "Afectados", "Unidad", "Eliminados", "Tratamiento"),
                 [(r["regla"], r["proceso"], r["afectados"], r["unidad"], r["registros_eliminados"], r["accion"]) for r in rules],
                 "Auditoría de reglas L01-L05 conservada; no se vuelve a limpiar el original",
                 prefix + "resumen_preparacion.json", limit=5)
    report.table("f03_balance_limpieza", "Balance de registros y normalización",
                 ("Operación", "Cantidad", "Interpretación"), [
                     ("Estructuras interpretadas de nuevo", summary["estructura_reconstruida"], "Separadores de ocupación; original intacto"),
                     ("Espacios recortados en campos seleccionados", summary["espacios_campos_seleccionados"], "Celdas de año, mes y domicilio"),
                     ("Registros excluidos", summary["registros_excluidos"], "Nacimientos descartados"),
                     ("Imputaciones", summary["imputaciones"], "Valores sustituidos"),
                     ("Deduplicaciones", summary["deduplicaciones"], "No se presume identidad por atributos"),
                     ("Domicilios desconocidos conservados", summary["desconocidos"], "Separados; incluidos en nacional")],
                 "Balance de conservación, separado de las alertas de fase 2", prefix + "resumen_preparacion.json")
    report.table("f03_volumen_etapas", "Cambio de estructura del dataset",
                 ("Etapa", "Filas", "Columnas", "Nacimientos", "Unidad"),
                 [(r["etapa"], r["filas"], r["columnas"], r["nacimientos_representados"], r["unidad"]) for r in summary["volumen"]],
                 "Selección de columnas y agregación por territorio-mes; menos filas no significa pérdida de nacimientos",
                 prefix + "resumen_preparacion.json")
    selected = d.read(prefix + "tablas/seleccion_variables.csv")
    report.table("f03_variables_seleccionadas", "Variables que construyen el panel (3 de 22)",
                 ("Variable original", "Uso"),
                 [(r["variable"], r["justificacion"]) for r in selected if r["decision"] == "Seleccionada"],
                 "Selección por unidad temporal y domicilio; las otras 19 no son predictores", prefix + "tablas/seleccion_variables.csv")
    panel = d.read(prefix + "datos_preparados/panel_departamental.csv")
    national = d.read(prefix + "datos_preparados/serie_nacional.csv")
    unknown = d.read(prefix + "datos_preparados/domicilio_desconocido.csv")
    monthly = defaultdict(int)
    for row in panel:
        monthly[row["fecha_mes"]] += int(row["nacidos_vivos"])
    unknown_by_date = {r["fecha_mes"]: int(r["nacidos_vivos"]) for r in unknown}
    balance = [[r["fecha_mes"][:7], int(r["nacidos_vivos"]), monthly[r["fecha_mes"]],
                unknown_by_date[r["fecha_mes"]],
                int(r["nacidos_vivos"]) - monthly[r["fecha_mes"]] - unknown_by_date[r["fecha_mes"]]]
               for r in national]
    if (len(panel) != summary["filas_panel"] or len(national) != summary["filas_nacional"]
            or len(unknown) != summary["filas_desconocidos"]
            or sum(int(r["nacidos_vivos"]) for r in panel) != summary["conocidos"]
            or sum(int(r["nacidos_vivos"]) for r in national) != summary["registros"]
            or sum(int(r["nacidos_vivos"]) for r in unknown) != summary["desconocidos"]):
        raise ValueError("El volumen de los datasets preparados no coincide con la auditoría.")
    if any(r[-1] != 0 for r in balance):
        raise ValueError("Falla la conciliación de nacimientos por mes.")
    report.table("f03_conciliacion", "Conciliación mensual recalculada",
                 ("Mes", "Nacional", "Territorios", "Desconocidos", "Diferencia"), balance,
                 "Nacional - suma(25 territorios) - desconocidos = 0", "CSV preparados de fase 3", limit=6)
    scope = national if report.selection["nivel"] == "nacional" else panel
    history = sorted((r for r in scope if r["id_serie"] == report.selection["id_serie"]), key=lambda r: r["fecha_mes"])
    if not history:
        raise ValueError("No hay historia para el ámbito seleccionado.")
    keys = [r["fecha_mes"] for r in history]
    dates = [int(r["anio"]) * 12 + int(r["mes"]) for r in history]
    nulls = sum(v in ("", None) for r in history for v in r.values())
    duplicate_count = len(keys) - len(set(keys))
    gaps = sum(b - a != 1 for a, b in zip(dates, dates[1:]))
    invalid = sum(int(r["nacidos_vivos"]) < 0 or not 1 <= int(r["mes"]) <= 12 or
                  r["fecha_mes"] != f"{int(r['anio']):04}-{int(r['mes']):02}-01" for r in history)
    if nulls or duplicate_count or gaps or invalid or len(history) != summary["meses"]:
        raise ValueError("La serie seleccionada no supera los controles temporales.")
    report.table("f03_controles_serie", "Controles del dataset seleccionado",
                 ("Control", "Resultado"),
                 [("Filas / columnas", f"{len(history)} / {len(history[0])}"), ("Claves duplicadas", duplicate_count),
                  ("Saltos mensuales", gaps), ("Celdas vacías", nulls), ("Fechas/conteos inválidos", invalid),
                  ("Meses con diferencia de conciliación", sum(r[-1] != 0 for r in balance))],
                 "Comprobación recalculada de claves, calendario, dominio y balance", "CSV preparados leídos en esta consulta")
    values = [int(r["nacidos_vivos"]) for r in history]
    report.table("f03_descripcion_serie", "Estadística del conteo mensual preparado",
                 ("Indicador", "Valor"),
                 [("Meses / nacimientos", f"{len(values)} / {sum(values)}"),
                  ("Media mensual", statistics.mean(values)), ("Mediana", statistics.median(values)),
                  ("Desviación poblacional", statistics.pstdev(values)), ("Mínimo mensual", min(values)),
                  ("Máximo mensual", max(values)), ("Meses con conteo cero", sum(v == 0 for v in values))],
                 "Resumen recalculado sobre todos los meses preparados; no interviene en la selección de modelos",
                 "Serie preparada del ámbito seleccionado")
    dictionary = d.read(prefix + "tablas/diccionario_datos_preparados.csv")
    report.table("f03_diccionario_preparado", "Mini diccionario del dataset preparado (6 columnas)",
                 ("Campo", "Tipo", "Procedencia", "Significado", "Ejemplo"),
                 [(r["campo"], r["tipo"], r["procedencia"], r["significado"], history[-1][r["campo"]]) for r in dictionary],
                 "Diccionario entregado contrastado con columnas y valores reales", prefix + "tablas/diccionario_datos_preparados.csv", limit=6)
    report.table("f03_serie_preparada", "Dataset preparado del territorio",
                 tuple(history[0]), [tuple(r.values()) for r in history],
                 "Serie agregada conservada; se exportan sus 137 filas", "CSV preparados de fase 3", limit=6)
    protocol = d.read(prefix + "datos_preparados/protocolo_temporal.json")
    report.table("f03_ventanas", "Particiones temporales",
                 ("Código", "Uso", "Origen", "Desde", "Hasta", "H", "Historia", "Observados"),
                 [(v["codigo"], v["uso"], v["origen"], v["primer_objetivo"], v["ultimo_objetivo"],
                   v["horizonte"], v["meses_historia"], v["objetivos_disponibles"]) for v in protocol["ventanas"]],
                 "Origen móvil con historia expansiva; sin mezcla aleatoria", prefix + "datos_preparados/protocolo_temporal.json", limit=6)
    inputs_path = prefix + "datos_preparados/ventanas/DEMO2026/" + report.selection["nivel"] + "/entradas.csv"
    inputs = [r for r in d.read(inputs_path) if r["id_serie"] == report.selection["id_serie"]]
    known = {r["fecha_mes"][:7]: int(r["nacidos_vivos"]) for r in history}
    for row in inputs:
        previous_year = f"{int(row['anio']) - 1:04}-{int(row['mes']):02}"
        if int(row["rezago_12"]) != known[previous_year]:
            raise ValueError("La entrada rezago_12 no corresponde al historial.")
    descriptions = {r["campo"]: (r["tipo"], r["significado"]) for r in dictionary}
    descriptions.update(origen=("Texto YYYY-MM", "Último mes de historia permitido"),
                        horizonte=("Entero 1-6", "Meses posteriores al origen"),
                        rezago_12=("Entero no negativo", "Conteo del mismo mes del año anterior; referencia REF_12"))
    report.table("f03_diccionario_entradas", "Mini diccionario de entradas de pronóstico (8 columnas)",
                 ("Campo", "Tipo", "Función", "Ejemplo"),
                 [(key, descriptions[key][0], descriptions[key][1], inputs[0][key]) for key in inputs[0]],
                 "Contrato de entradas; sin variable objetivo futura", inputs_path, limit=8)
    report.table("f03_entradas_demostracion", "Dataset de entrada para los seis meses de demostración",
                 tuple(inputs[0]), [tuple(r.values()) for r in inputs],
                 "Rezago anual comprobado con historia; no es un predictor externo en ETS/SARIMA", inputs_path, limit=6)
    report.note("137 meses de conciliación exacta. No se suman nacional y territorios entre sí. Los valores clínicos atípicos y los faltantes de campos no seleccionados no eliminan nacimientos.")
    return history


def phase4(report):
    report.heading(4)
    d = report.data
    f4 = "Fase_04_Modelado/"
    protocol = d.read(f4 + "configuracion/protocolo_modelado.json")
    d.read(f4 + "configuracion/seleccion_congelada.json")
    selected = report.selection
    candidates = [r for r in d.read(f4 + "resultados/comparacion_candidatos_2024.csv") if same_series(r, selected)]
    logs = [r for r in d.read(f4 + "resultados/ajustes_validacion.csv") if same_series(r, selected)]
    order = sorted(candidates, key=lambda r: (r["elegible"] != "True", float(r["wape"]) if r["wape"] else math.inf))
    report.table("f04_candidatos", "Comparación de los 15 candidatos (validación 2024)",
                 ("Candidato", "Familia", "Válidas/2", "Elegible", "WAPE %", "MAE", "Complejidad"),
                 [(r["candidato"], r["familia"], int(r["ventanas_correctas"]), r["elegible"] == "True",
                   number(r["wape"]), number(r["mae"]), int(r["complejidad"])) for r in order],
                 "Menor WAPE válido que REF_12; después MAE, complejidad y código", f4 + "resultados/comparacion_candidatos_2024.csv", limit=15)
    counts = Counter(r["estado"] for r in logs)
    report.table("f04_ajustes", "Estado de ejecuciones de validación",
                 ("Concepto", "Cantidad"),
                 [("Candidatos por serie", len(candidates)), ("Ventanas por candidato", len(protocol["ventanas_seleccion"])),
                  ("Ejecuciones de esta serie", len(logs)), ("Correctas", counts["correcto"]),
                  ("No elegibles / fallidas", len(logs) - counts["correcto"])],
                 "Conteo de la bitácora guardada; no se repite la búsqueda", f4 + "resultados/ajustes_validacion.csv")
    failures = [r for r in logs if r["estado"] != "correcto"]
    if failures:
        report.table("f04_fallos", "Fallos documentados",
                     ("Candidato", "Ventana", "Convergió", "Error"),
                     [(r["candidato"], r["ventana"], r["convergio"], r["error"]) for r in failures],
                     "Registro de candidatos rechazados", f4 + "resultados/ajustes_validacion.csv")
    config = json.loads(selected["configuracion_json"])
    structure = (f"({','.join(map(str, config['order']))})({','.join(map(str, config['seasonal_order'][:3]))})[12]"
                 if config["familia"] == "SARIMA" else config["id"])
    report.table("f04_seleccion", "Selección y configuración guardadas",
                 ("Propiedad", "Valor"),
                 [("Ganador de validación", selected["ganador_validacion"]), ("Aplicado tras reajuste", selected["candidato"]),
                  ("Estructura", structure), ("Motivo", selected["motivo"]),
                  ("WAPE aplicado / REF_12", f"{float(selected['wape_validacion']):.3f} / {float(selected['wape_referencia']):.3f}"),
                  ("Origen / meses", f"{selected['origen_refit']} / {selected['n_refit']}"),
                  ("Regla de respaldo", selected["fallback_refit"] or "No se necesitó")],
                 "Selección por serie; respaldo REF_12 ante fallo de reajuste", f4 + "resultados/seleccion_por_serie.csv")
    if config["familia"] == "ETS":
        components = [("Error", config["error"]), ("Tendencia", config["trend"] or "Sin tendencia"),
                      ("Estacionalidad", config["seasonal"]), ("Amortiguada", config["damped_trend"]),
                      ("Periodo", 12)]
    elif config["familia"] == "SARIMA":
        components = [("p,d,q", str(tuple(config["order"]))),
                      ("P,D,Q", str(tuple(config["seasonal_order"][:3]))), ("Periodo", 12),
                      ("Constante", config["trend"] == "c")]
    else:
        components = [("Regla", "Mismo mes del año anterior"), ("Rezago", 12), ("Coeficientes estimados", 0)]
    report.table("f04_componentes", "Componentes de la configuración aplicada", ("Componente", "Valor"), components,
                 "Estructura elegida; add=aditivo, mul=multiplicativo; los coeficientes se estiman aparte",
                 f4 + "configuracion/protocolo_modelado.json")
    parameters = [r for r in d.read(f4 + "resultados/parametros_modelos_refit.csv") if same_series(r, selected)]
    report.table("f04_parametros", "Parámetros estimados del modelo histórico",
                 ("Parámetro", "Valor", "Divisor de escala"),
                 [(r["parametro"], float(r["valor"]), float(r["factor_escala"])) for r in parameters],
                 "Estimación guardada en y/media(historia); los pronósticos vuelven a conteos",
                 f4 + "resultados/parametros_modelos_refit.csv", limit=10)
    diag = next(r for r in d.read(f4 + "resultados/diagnosticos_residuos.csv") if same_series(r, selected))
    report.table("f04_residuos", "Diagnóstico técnico del ajuste histórico",
                 ("n residuos", "Media", "RMSE", "p LB(12)", "p LB(24)"),
                 [[int(diag["n_residuos"]), float(diag["media_residuo"]), float(diag["rmse_residuo"]),
                   number(diag["ljungbox_p_12"]), number(diag["ljungbox_p_24"])]],
                 "Ljung-Box exploratorio; p<0,05 es alerta, no precisión futura", f4 + "resultados/diagnosticos_residuos.csv")
    report.note(diag["advertencia"])
    report.note("Reproduciendo seis puntos e intervalos desde el artefacto histórico; la primera carga de bibliotecas puede tardar.")
    d.read(f4 + selected["archivo_modelo"])
    d.read(f4 + "predicciones/reservados_2025_S1_sin_objetivos.csv")
    d.read(f4 + "programacion/modelos_pronostico.py")
    from consultar_modelo import consult
    result = consult(selected["id_serie"])
    report.table("f04_pronosticos_historicos", "Pronósticos reproducidos: enero-junio de 2025",
                 ("Mes", "Pronóstico", "LI 95 %", "LS 95 %"),
                 [(r["mes"], r["pronostico"], r["inferior_95"], r["superior_95"]) for r in result["predicciones"]],
                 "SHA-256 y reproducción con semilla; no se reentrena", f4 + selected["archivo_modelo"], limit=6)
    return result


def metrics(rows):
    if not rows:
        raise ValueError("No hay observaciones para medir desempeño.")
    actual = [float(r["real"]) for r in rows]
    predicted = [float(r["pronostico"]) for r in rows]
    if not all(math.isfinite(v) for v in actual + predicted):
        raise ValueError("Objetivos o pronósticos no finitos.")
    errors = [p - y for p, y in zip(predicted, actual)]
    sae = sum(abs(e) for e in errors)
    widths = [float(r["limite_superior_95"]) - float(r["limite_inferior_95"]) for r in rows]
    return dict(n=len(rows), wape=100 * sae / sum(actual) if sum(actual) else None,
                mae=sae / len(rows), rmse=math.sqrt(sum(e * e for e in errors) / len(rows)),
                sesgo=statistics.mean(errors), cobertura=100 * sum(float(r["limite_inferior_95"]) <= y <= float(r["limite_superior_95"])
                         for r, y in zip(rows, actual)) / len(rows),
                amplitud=statistics.mean(widths))


def phase5(report, historic):
    report.heading(5)
    d = report.data
    f5 = "Fase_05_Evaluacion/"
    selection = report.selection
    rows = [r for r in d.read(f5 + "predicciones/evaluacion_2025_y_contraste_2026.csv") if same_series(r, selection)]
    chosen_2025 = sorted((r for r in rows if r["estrategia"] == "seleccion" and r["fecha_mes"].startswith("2025")), key=lambda r: r["fecha_mes"])
    first_semester = {r["fecha_mes"][:7]: r for r in chosen_2025 if r["ventana"] == "T2025_S1"}
    for pred in historic["predicciones"]:
        r = first_semester[pred["mes"]]
        if not math.isclose(pred["pronostico"], float(r["pronostico"]), rel_tol=1e-10, abs_tol=1e-8):
            raise ValueError("La evaluación no coincide con el modelo histórico reproducido.")
    report.table("f05_errores_2025", "Evaluación mes a mes de 2025",
                 ("Mes", "Origen", "Real", "Pronóstico", "Error", "|Error|", "Dentro 95 %"),
                 [(r["fecha_mes"][:7], r["origen"], int(r["real"]), float(r["pronostico"]),
                   float(r["pronostico"]) - int(r["real"]), abs(float(r["pronostico"]) - int(r["real"])),
                   float(r["limite_inferior_95"]) <= int(r["real"]) <= float(r["limite_superior_95"])) for r in chosen_2025],
                 "Error=pronóstico-real; signo positivo indica sobreestimación; sin redondear", f5 + "predicciones/evaluacion_2025_y_contraste_2026.csv", limit=12)
    calculated = {}
    scores = []
    for year, expected in (("2025", 12), ("2026", 5)):
        for strategy in ("seleccion", "referencia"):
            subset = [r for r in rows if r["fecha_mes"].startswith(year) and r["estrategia"] == strategy]
            if len(subset) != expected or len({r["fecha_mes"] for r in subset}) != expected:
                raise ValueError("Fechas repetidas o muestra incompleta en la evaluación.")
            m = metrics(subset)
            calculated[(year, strategy)] = m
            scores.append([year if year == "2025" else "2026 ene-may", strategy, m["n"], m["wape"], m["mae"],
                           m["rmse"], m["sesgo"], m["cobertura"], m["amplitud"]])
    report.table("f05_metricas", "Métricas recalculadas de selección y referencia",
                 ("Periodo", "Estrategia", "n", "WAPE %", "MAE", "RMSE", "Sesgo", "Cobert. %", "Ancho 95 %"), scores,
                 "WAPE=100*sum|e|/sum(real); MAE=media|e|; RMSE=raíz(media e²)", f5 + "predicciones/evaluacion_2025_y_contraste_2026.csv")
    comparisons = []
    for year in ("2025", "2026"):
        a, b = calculated[(year, "seleccion")], calculated[(year, "referencia")]
        delta = b["wape"] - a["wape"]
        comparisons.append([year, delta, 100 * delta / b["wape"] if b["wape"] else None,
                            "Mejora" if delta > 1e-9 else "Empeora" if delta < -1e-9 else "Iguala"])
    report.table("f05_comparacion", "Ventaja frente a REF_12 en el ámbito seleccionado",
                 ("Periodo", "Reducción WAPE (puntos)", "Reducción relativa %", "Resultado"), comparisons,
                 "Diferencia=referencia-selección; se evalúa sin cambiar configuraciones", "Métricas recalculadas en esta consulta")
    logs = [r for r in d.read(f5 + "resultados/ejecuciones_por_origen.csv") if same_series(r, selection)]
    report.table("f05_reajustes", "Modelos efectivamente aplicados en cada origen",
                 ("Ventana", "Origen", "Historia", "Fijo", "Aplicado", "Respaldo"),
                 [(r["ventana"], r["origen"], int(r["n_historia"]), r["candidato_fijo"], r["candidato_aplicado"],
                   r["respaldo"] == "True") for r in logs],
                 "Configuración fija; parámetros actualizados por origen; fallos con respaldo previsto",
                 f5 + "resultados/ejecuciones_por_origen.csv")
    all_rows = d.read(f5 + "predicciones/evaluacion_2025_y_contraste_2026.csv")
    global_metrics = []
    for level in ("departamental", "nacional"):
        for strategy in ("seleccion", "referencia"):
            m = metrics([r for r in all_rows if r["nivel"] == level and r["estrategia"] == strategy and r["fecha_mes"].startswith("2025")])
            global_metrics.append([level, strategy, m["n"], m["wape"], m["mae"]])
    report.table("f05_resultado_global", "Criterio global de precisión (2025)",
                 ("Nivel", "Estrategia", "n", "WAPE %", "MAE"), global_metrics,
                 "WAPE conjunto desde errores individuales; no promedio de WAPE territoriales", f5 + "predicciones/evaluacion_2025_y_contraste_2026.csv")
    criteria = d.read(f5 + "resultados/criterios_de_exito.csv")
    report.table("f05_criterios", "Revisión de criterios y estado de entrega",
                 ("Código", "Dimensión", "Estado documentado"),
                 [(r["codigo"], r["dimension"], r["estado"]) for r in criteria],
                 "Criterios actualizados con la entrega comprobada de fase 6", f5 + "resultados/criterios_de_exito.csv")
    report.note("Los resultados son retrospectivos. El WAPE no es una probabilidad de acierto; se revisan también sesgo, cobertura y amplitud. El cumplimiento global no implica mejora de cada territorio.")


def phase6(report, history):
    report.heading(6)
    d = report.data
    f6 = "Fase_06_Despliegue/"
    meta = d.read(f6 + "configuracion/modelos_demostracion.json")
    model = next(r for r in meta["modelos"] if same_series(r, report.selection))
    artifact = f6 + model["archivo_modelo"]
    raw = d.read(artifact)
    if hashlib.sha256(raw).hexdigest() != model["sha256_modelo"]:
        raise ValueError("La huella del modelo de despliegue no coincide.")
    from modelos_pronostico import huella_historia, pronosticar
    bundle = pickle.loads(gzip.decompress(raw))
    if (bundle["origen"] != meta["origen"] or len(bundle["historia"]) != len(history)
            or huella_historia(history) != model["sha256_historia"]
            or bundle["sha256_historia"] != model["sha256_historia"]
            or bundle["configuracion"]["id"] != model["candidato_aplicado"]):
        raise ValueError("Modelo, configuración o historia de despliegue incompatibles.")
    stored = sorted((r for r in d.read(f6 + "datos/pronosticos_demostracion.csv") if same_series(r, report.selection)),
                    key=lambda r: int(r["horizonte"]))
    if len(stored) != meta["horizonte"]:
        raise ValueError("Horizonte incompleto en la demostración.")
    report.note("Reproduciendo el modelo final actualizado hasta mayo de 2026...")
    result = pronosticar(bundle, meta["horizonte"], semilla=model["semilla"], repeticiones=2000)
    for key, csv_key in (("pronostico", "pronostico"), ("limite_inferior", "limite_inferior_95"), ("limite_superior", "limite_superior_95")):
        if len(result[key]) != len(stored) or any(not math.isclose(float(v), float(r[csv_key]), rel_tol=1e-10, abs_tol=1e-8) for v, r in zip(result[key], stored)):
            raise ValueError("El pronóstico reproducido difiere del entregado.")
    report.table("f06_modelo_final", "Ficha técnica del modelo final",
                 ("Propiedad", "Valor"),
                 [("Configuración", bundle["configuracion"]["id"]), ("Familia", model["familia"]),
                  ("Origen", meta["origen"]), ("Historia / horizonte", f"{len(history)} / {meta['horizonte']} meses"),
                  ("Divisor de escala", bundle["escala_entrenamiento"]), ("Convergencia", bundle["convergio"]),
                  ("Respaldo", model["respaldo"]), ("Semilla / trayectorias ETS", f"{model['semilla']} / 2000"),
                  ("Intervalo", result["metodo_intervalo"]), ("SHA-256 del artefacto", model["sha256_modelo"])],
                 "Identidad, historia y reproducción comprobadas contra el artefacto", artifact)
    lookup = {r["fecha_mes"][:7]: int(r["nacidos_vivos"]) for r in history}
    forecast = []
    for i, row in enumerate(stored):
        month = row["fecha_mes"][:7]
        reference = lookup[f"{int(month[:4]) - 1:04}" + month[4:]]
        point = float(result["pronostico"][i])
        low, high = float(result["limite_inferior"][i]), float(result["limite_superior"][i])
        if not 0 <= low <= point <= high:
            raise ValueError("Intervalo no negativo u ordenado incorrectamente.")
        forecast.append([month, i + 1, point, low, high, high - low, reference, point - reference])
    report.table("f06_pronosticos", "Pronóstico final reproducido: junio-noviembre de 2026",
                 ("Mes", "h", "Pronóstico", "LI 95 %", "LS 95 %", "Amplitud", "REF_12", "Diferencia"), forecast,
                 "Intervalos nominales; diferencia frente a REF_12 no es error porque no hay observados", f6 + "datos/pronosticos_demostracion.csv", limit=6)
    report.table("f06_resumen_puntual", "Resumen de los seis pronósticos puntuales",
                 ("Indicador", "Valor"),
                 [("Suma de puntos", sum(r[2] for r in forecast)), ("Promedio mensual", statistics.mean(r[2] for r in forecast)),
                  ("Suma de REF_12", sum(r[6] for r in forecast)), ("Observados de este horizonte", None),
                  ("WAPE futuro", None)],
                 "Suma de expectativas; no se suman límites para formar un intervalo acumulado", "Pronósticos reproducidos")
    params = [r for r in d.read(f6 + "resultados/parametros_demostracion.csv") if same_series(r, report.selection)]
    report.table("f06_parametros", "Parámetros del reajuste final",
                 ("Parámetro", "Valor"), [(r["parametro"], float(r["valor"])) for r in params],
                 "Parámetros guardados del origen mayo de 2026, en la escala indicada en la ficha",
                 f6 + "resultados/parametros_demostracion.csv", limit=10)
    close = d.read(f6 + "resultados/resumen_cierre_fase_6.json")
    report.table("f06_entrega", "Entregables y verificaciones",
                 ("Elemento", "Estado / cantidad"),
                 [("Modelos / pronósticos de la entrega", f"{close['modelos']} / {close['pronosticos']}"),
                  ("Controles datos-modelos (entrega)", close["controles_modelos"]),
                  ("Controles interfaz / documentos (entrega)", f"{close['controles_interfaz']} / {close['controles_documentos']}"),
                  ("C4: entrega de consulta y manual", close["correcto"]),
                  ("Esta consulta: puntos e intervalos", "Reproducidos para el ámbito seleccionado"),
                  ("Aplicación prevista", "Apoyo a la planificación de servicios y recursos")],
                 "Verificaciones de la entrega y de la revisión integral; reproducción del ámbito consultado",
                 f6 + "resultados/resumen_cierre_fase_6.json")
    report.note("Consulta gráfica: Abrir_proyecto.cmd. La demostración no tiene observados futuros en esta fuente; no se calcula precisión de junio-noviembre de 2026.")


def run(selection, pause=False, *, root=None, output=None, export=True):
    data = Data(root or ROOT)
    report = Report(selection, data, pause)
    # Contrastar también la entrada de selección usada para esta consulta.
    frozen = data.read("Fase_04_Modelado/configuracion/seleccion_congelada.json")
    if selection not in frozen["seleccion"]:
        raise ValueError("La selección no pertenece al proyecto indicado.")
    phase1(report)
    profile = phase2(report)
    history = phase3(report, profile)
    historic = phase4(report)
    phase5(report, historic)
    phase6(report, history)
    if export:
        output = output or data.root / "Repeticiones" / "Recorridos" / (datetime.now().strftime("%Y%m%d_%H%M%S_%f") + "_" + selection["id_serie"])
        target = report.export(output)
        print(f"\nTablas generadas: {len(report.tables)} | Carpeta: {target}", flush=True)
        print("Abre informe.html para ver todas las tablas; CSV para Excel y resumen.txt para lectura.", flush=True)
    print("\nRecorrido técnico completado.", flush=True)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--territorio", help="Nombre o código: Moquegua, 18 o PE.")
    parser.add_argument("--pausa", action="store_true", help="Esperar Enter entre fases.")
    parser.add_argument("--listar", action="store_true", help="Listar los 26 ámbitos.")
    parser.add_argument("--salida", type=Path, help="Carpeta nueva para CSV, HTML, TXT y huellas.")
    parser.add_argument("--sin-exportar", action="store_true", help="Mostrar el recorrido sin generar archivos.")
    parser.add_argument("--proyecto", type=Path, default=ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    root = args.proyecto.resolve()
    sys.path.insert(0, str(root / "Fase_04_Modelado" / "programacion"))
    try:
        from consultar_modelo import identify, listing
        if args.listar:
            listing()
            return 0
        if args.salida and args.sin_exportar:
            raise ValueError("Combina --salida con exportación; elimina --sin-exportar.")
        if args.salida and args.salida.exists():
            raise FileExistsError("La carpeta de salida ya existe; utiliza una nueva.")
        territory = args.territorio
        if territory is None:
            listing()
            territory = input("\nTerritorio [Moquegua]: ").strip() or "Moquegua"
        run(identify(territory), args.pausa, root=root, output=args.salida, export=not args.sin_exportar)
    except KeyboardInterrupt:
        print("\nRecorrido interrumpido.", file=sys.stderr)
        return 130
    except (EOFError, ImportError, OSError, RuntimeError, ValueError, KeyError, StopIteration) as exc:
        print(f"No se pudo completar el recorrido: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
