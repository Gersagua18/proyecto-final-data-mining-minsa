"""Piloto CNV 10–19 años. Se ejecuta con las dependencias de requirements.txt del proyecto."""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
FASE4 = ROOT / "Fase_04_Modelado"
sys.path.insert(0, str(FASE4 / "programacion"))
from modelos_pronostico import AjusteRechazado, ajustar, np, pronosticar

CUT = (2026, 5)
SHA = "9872da47c0b39e086176ef88cb0b283594f206033f0f8c5f1a82a72aa159705a"
METODOS = ("mismos_meses", "ajuste_interanual", "ETS")


def guardar(nombre, filas):
    with (OUT / nombre).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=filas[0])
        w.writeheader()
        w.writerows(filas)


def presentar(resultados, validacion):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    resumen = []
    for periodo in [*range(2021, 2026), "2021–2025"]:
        casos = [r for r in validacion if r["codigo"] != "ND" and
                 (isinstance(periodo, str) or r["anio"] == periodo)]
        mae = sum(r["error_absoluto"] for r in casos)/len(casos)
        ref = sum(r["error_referencia"] for r in casos)/len(casos)
        aciertos = sum((r["cierre_estimado"] > r["cierre_anterior"]) ==
                       (r["cierre_real"] > r["cierre_anterior"]) for r in casos)
        resumen.append(dict(periodo=periodo, casos=len(casos), mae=round(mae, 2),
                            mae_referencia=round(ref, 2), reduccion_error_pct=round(100*(1-mae/ref), 2),
                            aciertos_aumento_frente_a_sin_aumento=aciertos))
    guardar("metricas.csv", resumen)
    filas = sorted((r for r in resultados if r["codigo"] != "ND"), key=lambda r:r["cierre_estimado"])
    fig, ax = plt.subplots(figsize=(9, 10))
    nombres = [r["departamento"] for r in filas]
    observados = [r["observados_ene_may"] for r in filas]
    ax.barh(nombres, observados, color="#14646a", label="Registrados · enero–mayo")
    ax.barh(nombres, [r["previstos_jun_dic"] for r in filas], left=observados,
            color="#92c9cf", label="Pronóstico · junio–diciembre")
    for i, fila in enumerate(filas):
        ax.text(fila["cierre_estimado"]+55, i, f'{fila["cierre_estimado"]:,}'.replace(",", " "),
                va="center", fontsize=9)
    ax.set_xlim(0, max(r["cierre_estimado"] for r in filas)*1.14)
    ax.set_xlabel("Nacidos vivos por departamento de domicilio materno")
    ax.set_title("Nacimientos de madres de 10 a 19 años en 2026", loc="left", pad=33, fontsize=16)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1), ncol=2, frameon=False)
    ax.spines[["top","right","left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.tight_layout()
    fig.savefig(OUT / "pronostico_territorial_2026.png", dpi=150)
    plt.close(fig)


def preparar(archivo):
    catalogo = ROOT / "Fase_03_Preparacion_Datos/datos_preparados/catalogo_territorial.csv"
    with catalogo.open(encoding="utf-8-sig") as f:
        nombres = {r["id_serie"]: r["departamento"] for r in csv.DictReader(f)}
    nombres["ND"] = "Domicilio desconocido"
    datos, fechas, calidad = Counter(), set(), Counter()
    firma = hashlib.sha256()
    with archivo.open("rb") as f:
        cabecera = f.readline()
        firma.update(cabecera)
        h = cabecera.decode("utf-8-sig").strip().split(";")
        assert len(h) == 22 and h[8] == "Edad_Madre" and h[-5] == "IdUbigeoInei"
        for linea in f:
            firma.update(linea)
            r = linea.rstrip(b"\r\n").split(b";")
            edad = int(r[8])
            calidad["registros_fuente"] += 1
            if not 10 <= edad <= 19:
                continue
            y, m = int(r[0]), int(r[1])
            fechas.add((y, m))
            geo = r[-5].strip()  # Índice desde el final por los separadores observados en ocupación.
            if geo in (b"", b"-1", b"IGNORADO"):
                codigo = "ND"
            elif len(geo) == 6 and geo.isdigit() and geo[:2].decode() in nombres:
                codigo = geo[:2].decode()
            else:
                raise ValueError("Ubigeo inesperado")
            grupo = "10_14" if edad < 15 else "15_19"
            datos[codigo, y, m, grupo] += 1
            calidad[grupo] += 1
            if codigo == "ND":
                calidad["sin_departamento"] += 1
    assert firma.hexdigest() == SHA
    calendario = [(y, m) for y in range(2015, 2027) for m in range(1, 13) if (y, m) <= CUT]
    assert set(calendario) == fechas
    panel = []
    for codigo, nombre in nombres.items():
        for y, m in calendario:
            menor, mayor = [datos[codigo, y, m, g] for g in ("10_14", "15_19")]
            panel.append(dict(codigo=codigo, departamento=nombre, anio=y, mes=m,
                              nacidos_10_14=menor, nacidos_15_19=mayor, nacidos_10_19=menor+mayor))
    return panel, calidad


def evaluar_serie(serie, config):
    valores = {(r["anio"], r["mes"]): r["nacidos_10_19"] for r in serie}
    codigo, nombre = serie[0]["codigo"], serie[0]["departamento"]
    historia = [dict(id_serie=codigo, departamento=nombre, fecha_mes=f'{r["anio"]}-{r["mes"]:02}-01',
                     nacidos_vivos=r["nacidos_10_19"]) for r in serie]
    metricas_previas, validacion = {}, []
    for y in range(2019, 2027):
        periodo = f"{y}-05"
        observados = sum(valores[y, m] for m in range(1, 6))
        previos = sum(valores[y-1, m] for m in range(1, 6))
        referencia = sum(valores[y-1, m] for m in range(6, 13))
        opciones = {"mismos_meses": referencia}
        if previos:
            opciones["ajuste_interanual"] = referencia * observados / previos
        try:
            pasado = [r for r in historia if r["fecha_mes"][:7] <= periodo]
            ajuste = ajustar(pasado, config, periodo)
            opciones["ETS"] = float(sum(pronosticar(ajuste, 7, intervalos=False)["pronostico"]))
        except (AjusteRechazado, np.linalg.LinAlgError):
            pass
        if y >= 2021:
            anteriores = [metricas_previas[y-2], metricas_previas[y-1]]
            elegibles = [k for k in METODOS if k in opciones and all(k in e for e in anteriores)]
            ganador = min(elegibles, key=lambda k: sum(e[k] for e in anteriores))
            futuro = int(np.floor(opciones[ganador] + .5))
            fila = dict(anio=y, codigo=codigo, departamento=nombre, metodo=ganador,
                        observados_ene_may=observados, previstos_jun_dic=futuro, cierre_estimado=observados+futuro,
                        cierre_anterior=previos+referencia)
            if y == 2026:
                fila["variacion_frente_a_2025"] = fila["cierre_estimado"] - fila["cierre_anterior"]
                fila["mae_historico_2021_2025"] = sum(r["error_absoluto"] for r in validacion)/len(validacion)
                return fila, validacion
        real = sum(valores[y, m] for m in range(6, 13))
        metricas_previas[y] = {k: abs(v-real) for k, v in opciones.items()}
        if y >= 2021:
            validacion.append(dict(**fila, cierre_real=observados+real, error_absoluto=abs(real-futuro),
                                   error_referencia=abs(real-referencia)))


def main(archivo):
    panel, calidad = preparar(archivo)
    config = json.loads((FASE4 / "configuracion/protocolo_modelado.json").read_text(encoding="utf-8"))
    config = next(c for c in config["candidatos"] if c["id"] == "ETS_A_Ad_A")
    resultados, validacion = [], []
    for codigo in sorted({r["codigo"] for r in panel}):
        fila, historial = evaluar_serie([r for r in panel if r["codigo"] == codigo], config)
        resultados.append(fila)
        validacion.extend(historial)
    guardar("panel_mensual_por_edad.csv", panel)
    guardar("pronostico_2026.csv", resultados)
    guardar("validacion_2021_2025.csv", validacion)
    presentar(resultados, validacion)
    print(dict(calidad))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cnv", type=Path)
    main(p.parse_args().cnv)
