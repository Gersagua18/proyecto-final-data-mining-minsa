# -*- coding: utf-8 -*-
"""Gráficos exploratorios y de diagnóstico de calidad del CNV enfocados en maternidad adolescente (10–19 años).
No entrena modelos ni altera la fuente original.
"""
from pathlib import Path
from datetime import datetime
import argparse
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter

BASE = Path(__file__).resolve().parent.parent
BLUE = "#1F637A"
TEAL = "#2A8C76"
LIGHT = "#9CC2CE"
ORANGE = "#B85D3B"
GOLD = "#A97C2F"
GRAY = "#6C757D"
GRID = "#DDE3E6"


def miles(x, pos=None):
    return f"{int(round(x)):,}".replace(",", " ")


def style(ax, axis="y"):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis=axis, color=GRID, lw=0.6)
    ax.set_axisbelow(True)


def guardar(fig, out: Path, name: str):
    fig.savefig(out / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main(base: Path):
    d = json.loads((base / "perfil_datos.json").read_text(encoding="utf-8"))
    ad = d["adolescente"]
    out = base / "graficos"
    out.mkdir(exist_ok=True)

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.titlesize": 11.2,
        "axes.titleweight": "bold",
    })

    # -------------------------------------------------------------------------
    # FIGURA 1: Evolución mensual nacional de nacimientos adolescentes (10–19, 15–19 y 10–14)
    # -------------------------------------------------------------------------
    mensual = ad["mensual"]
    x = [datetime.strptime(r["periodo"], "%Y-%m") for r in mensual]
    y_1019 = [r["nacidos_10_19"] for r in mensual]
    y_1519 = [r["nacidos_15_19"] for r in mensual]
    y_1014 = [r["nacidos_10_14"] for r in mensual]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9.2, 4.9), sharex=True, gridspec_kw={"height_ratios": [2.1, 1.15]})
    ax1.plot(x, y_1019, color=BLUE, lw=1.7, label="Total 10–19 años")
    ax1.plot(x, y_1519, color=TEAL, lw=1.25, ls="--", label="Subgrupo 15–19 años")
    ax1.axvline(datetime(2021, 1, 1), color=GRAY, ls=":", lw=1.0, label="Inicio de cortes evaluados (2021)")
    ax1.set_title("Evolución mensual de nacidos vivos de madres adolescentes, enero 2015–mayo 2026")
    ax1.set_ylabel("Nacidos vivos / mes")
    ax1.yaxis.set_major_formatter(FuncFormatter(miles))
    style(ax1, "y")
    ax1.legend(loc="upper right", frameon=False, fontsize=8.5)

    ax2.plot(x, y_1014, color=ORANGE, lw=1.4, label="Subgrupo 10–14 años")
    ax2.axvline(datetime(2021, 1, 1), color=GRAY, ls=":", lw=1.0)
    ax2.set_ylabel("10–14 años")
    ax2.set_xlabel("Mes de nacimiento")
    ax2.set_xlim(x[0], x[-1])
    ax2.xaxis.set_major_locator(mdates.YearLocator())
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax2.yaxis.set_major_formatter(FuncFormatter(miles))
    style(ax2, "y")
    ax2.legend(loc="upper right", frameon=False, fontsize=8.5)
    fig.tight_layout(h_pad=0.8)
    guardar(fig, out, "01_evolucion_mensual.png")

    # -------------------------------------------------------------------------
    # FIGURA 2: Perfil mensual relativo en maternidad adolescente (10–19 años)
    # -------------------------------------------------------------------------
    s20 = ad["perfil_mensual_2015_2020"]
    s25 = ad["perfil_mensual_2015_2025"]
    m = [r["mes"] for r in s20]
    fig, ax = plt.subplots(figsize=(9.0, 3.7))
    ax.fill_between(m, [r["q1"] for r in s20], [r["q3"] for r in s20], color=LIGHT, alpha=0.45, label="Cuartiles 25–75 % (2015–2020)")
    ax.plot(m, [r["media_indice"] for r in s20], "-o", color=BLUE, lw=1.8, markersize=5, label="Índice medio preevaluación (2015–2020)")
    ax.plot(m, [r["media_indice"] for r in s25], "--s", color=GOLD, lw=1.3, markersize=4, label="Índice medio 11 años completos (2015–2025)")
    ax.axhline(100, color="#666666", ls=":", lw=1.0)
    ax.set_xticks(m, ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"])
    ax.set_title("Perfil mensual relativo de nacimientos en madres de 10 a 19 años")
    ax.set_ylabel("Índice (promedio mensual del año = 100)")
    ax.set_xlabel("Mes de nacimiento")
    style(ax, "y")
    ax.legend(loc="best", frameon=False, fontsize=8.3)
    guardar(fig, out, "02_perfil_mensual.png")

    # -------------------------------------------------------------------------
    # FIGURA 3: Proporción adolescente por departamento (2025) y cambio 2024 -> 2025
    # -------------------------------------------------------------------------
    terr = [r for r in ad["territorios"] if r["codigo"] != "ND"]
    terr_sorted = sorted(terr, key=lambda r: r["proporcion_adolescente_2025_pct"])

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(10.2, 6.4), sharey=True, gridspec_kw={"width_ratios": [1.15, 1.0]})
    deps = [r["departamento"] for r in terr_sorted]
    props = [r["proporcion_adolescente_2025_pct"] for r in terr_sorted]
    cambios = [r["cambio_2024_2025"] for r in terr_sorted]

    nac_prop_2025 = next(r["proporcion_10_19_sobre_cnv_pct"] for r in ad["anual"] if r["anio"] == "2025")
    axL.barh(deps, props, color=BLUE, height=0.72)
    axL.axvline(nac_prop_2025, color=ORANGE, ls="--", lw=1.1, label=f"Promedio nacional 2025 ({nac_prop_2025:.1f} %)")
    axL.set_title("A. Proporción adolescente en 2025 (%)", fontsize=10.3)
    axL.set_xlabel("% sobre nacidos vivos del territorio")
    style(axL, "x")
    max_p = max(props)
    axL.set_xlim(0, max_p + 4.2)
    for i, val in enumerate(props):
        axL.text(val + 0.25, i, f"{val:.1f} %", va="center", fontsize=7.6)
    axL.legend(loc="lower right", frameon=False, fontsize=7.8)

    bar_colors = [ORANGE if c > 0 else "#7F9AA8" for c in cambios]
    axR.barh(deps, cambios, color=bar_colors, height=0.72)
    axR.axvline(0, color="#333333", lw=0.9)
    axR.set_title("B. Cambio 2024 → 2025 (10–19 años)", fontsize=10.3)
    axR.set_xlabel("Diferencia de nacimientos (2025 − 2024)")
    style(axR, "x")
    min_c, max_c = min(cambios), max(cambios)
    span = max_c - min_c
    axR.set_xlim(min_c - span * 0.22, max_c + span * 0.24)
    for i, c in enumerate(cambios):
        sign = "+" if c > 0 else ""
        ha = "left" if c >= 0 else "right"
        dx = span * 0.02 if c >= 0 else -span * 0.02
        fw = "bold" if c > 0 else "normal"
        col = "#8C3318" if c > 0 else "#333333"
        axR.text(c + dx, i, f"{sign}{c}", va="center", ha=ha, fontsize=7.6, fontweight=fw, color=col)

    fig.suptitle("Brecha territorial de maternidad adolescente (10–19 años): proporción y variación reciente", fontsize=11.5, fontweight="bold", y=0.995)
    fig.tight_layout()
    guardar(fig, out, "03_distribucion_territorial.png")

    # -------------------------------------------------------------------------
    # FIGURA 4: Valores sin información por variable (corte completo vs 10–19)
    # -------------------------------------------------------------------------
    q_map_adol = {r["variable"]: r["porcentaje_sin_informacion"] for r in ad["calidad_10_19"]}
    quality = sorted(
        [r for r in d["calidad"] if r["sin_informacion"] > 0 or q_map_adol[r["variable"]] > 0],
        key=lambda r: r["porcentaje_sin_informacion"],
    )
    fig, ax = plt.subplots(figsize=(9.0, 5.1))
    y_pos = list(range(len(quality)))
    v_all = [r["porcentaje_sin_informacion"] for r in quality]
    v_adol = [q_map_adol[r["variable"]] for r in quality]

    ax.barh([y - 0.18 for y in y_pos], v_all, height=0.36, color="#8CB6C2", label="CNV completo (N = 5 065 065)")
    ax.barh([y + 0.18 for y in y_pos], v_adol, height=0.36, color=ORANGE, label="Madres 10–19 años (n = 667 429)")
    ax.set_yticks(y_pos, [r["variable"] for r in quality])
    ax.set_title("Porcentaje de registros sin información (-1 o IGNORADO) por variable")
    ax.set_xlabel("Porcentaje sin información (%)")
    style(ax, "x")
    ax.set_xlim(0, 113)
    for i, (va, vd) in enumerate(zip(v_all, v_adol)):
        mx = max(va, vd)
        ax.text(mx + 0.8, i, f"CNV {va:.2f} % | 10–19: {vd:.2f} %", va="center", fontsize=7.3, color="#222222")
    ax.legend(loc="lower right", frameon=False, fontsize=8.4)
    fig.tight_layout()
    guardar(fig, out, "04_sin_informacion.png")

    # -------------------------------------------------------------------------
    # FIGURA 5: Distribuciones numéricas y alertas IQR (subconjunto 10–19 y Edad_Madre total)
    # -------------------------------------------------------------------------
    fig, axs = plt.subplots(2, 2, figsize=(9.0, 5.5))
    panels = [
        (ad["estadisticas_10_19"]["PESO_NACIDO"], "Peso al nacer en madres 10–19 (g)", LIGHT, BLUE),
        (ad["estadisticas_10_19"]["TALLA_NACIDO"], "Talla al nacer en madres 10–19 (cm)", LIGHT, BLUE),
        (ad["estadisticas_10_19"]["DUR_EMB_PARTO"], "Gestación en madres 10–19 (semanas)", LIGHT, BLUE),
        (d["estadisticas"]["Edad_Madre"], "Edad materna en el CNV completo (años)", "#E4C5AF", ORANGE),
    ]
    for ax, (st, label, box_c, med_c) in zip(axs.flat, panels):
        ax.bxp(
            [dict(
                med=st["mediana"],
                q1=st["q1"],
                q3=st["q3"],
                whislo=st["bigote_inferior"],
                whishi=st["bigote_superior"],
                fliers=[],
            )],
            positions=[1],
            widths=0.44,
            patch_artist=True,
            boxprops={"facecolor": box_c, "edgecolor": "#444444", "linewidth": 0.9},
            medianprops={"color": med_c, "linewidth": 2.0},
            whiskerprops={"color": "#444444"},
            capprops={"color": "#444444"},
        )
        ax.set_title(label, fontsize=9.8)
        ax.set_xticks([])
        style(ax, "y")
        ax.text(
            0.5, -0.14,
            f"Mediana: {st['mediana']:.1f}  |  Rango: {st['minimo']:g}–{st['maximo']:g}  |  Alertas IQR: {miles(st['alertas_iqr'])} ({st['porcentaje_alertas']:.2f} %)",
            transform=ax.transAxes,
            ha="center",
            fontsize=7.8,
        )
    fig.suptitle("Distribuciones numéricas y alertas exploratorias de 1,5 IQR", fontsize=11.5, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95], h_pad=2.8)
    guardar(fig, out, "05_distribuciones_numericas.png")
    print("Cinco gráficos exploratorios generados correctamente.")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--fase", type=Path, default=BASE)
    main(p.parse_args().fase)
