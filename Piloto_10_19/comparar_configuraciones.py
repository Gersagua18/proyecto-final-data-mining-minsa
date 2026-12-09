"""Contrasta las configuraciones del repositorio respetando los cortes del piloto."""
import csv
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ejecutar import OUT, FASE4, ajustar, pronosticar, AjusteRechazado, guardar, np


def evaluar(codigo):
    with (OUT / "panel_mensual_por_edad.csv").open(encoding="utf-8-sig") as f:
        filas = [r for r in csv.DictReader(f) if r["codigo"] == codigo]
    meses = {(int(r["anio"]), int(r["mes"])): int(r["nacidos_10_19"]) for r in filas}
    historia = [dict(id_serie=codigo, departamento=r["departamento"], fecha_mes=f'{r["anio"]}-{int(r["mes"]):02d}-01',
                     nacidos_vivos=int(r["nacidos_10_19"])) for r in filas]
    configs = json.loads((FASE4/"configuracion/protocolo_modelado.json").read_text(encoding="utf-8"))["candidatos"]
    anteriores = {}
    pruebas, ajustes = [], []
    for anio in range(2019, 2027):
        origen = f"{anio}-05"
        pasado = [r for r in historia if r["fecha_mes"][:7] <= origen]
        real_mayo = sum(meses[anio, m] for m in range(1, 6))
        mayo_anterior = sum(meses[anio-1, m] for m in range(1, 6))
        opciones = {}
        for conf in configs:
            metodo = conf["id"]
            motivo = ""
            try:
                modelo = ajustar(pasado, conf, origen)
                opciones[metodo] = float(sum(pronosticar(modelo, 7, intervalos=False)["pronostico"]))
            except (AjusteRechazado, np.linalg.LinAlgError) as e:
                motivo = str(e)
            ajustes.append(dict(codigo=codigo, anio=anio, modelo=metodo,
                                previsto=opciones.get(metodo), motivo_descarte=motivo))
        ref = opciones["REF_12"]
        if mayo_anterior:
            opciones["ajuste_interanual"] = ref * real_mayo/mayo_anterior
        estrategias = {"Referencia": ["REF_12"], "Piloto": ["REF_12","ajuste_interanual","ETS_A_Ad_A"],
                       "ETS_SARIMA_REF": [c["id"] for c in configs],
                       "Ampliado_con_interanual": list(opciones)}
        ganadores = {}
        if anio >= 2021:
            for nombre, lista in estrategias.items():
                validos = [k for k in lista if k in opciones and all(k in anteriores[a] for a in (anio-2, anio-1))]
                ganadores[nombre] = min(validos, key=lambda k: anteriores[anio-2][k] + anteriores[anio-1][k])
        real = None if anio == 2026 else sum(meses[anio,m] for m in range(6, 13))
        if real is not None:
            anteriores[anio] = {k: abs(v-real) for k,v in opciones.items()}
        for nombre, elegido in ganadores.items():
            pred = int(np.floor(opciones[elegido]+0.5))
            pruebas.append(dict(anio=anio,codigo=codigo, departamento=filas[0]["departamento"],
                                estrategia=nombre, elegido=elegido, previsto_jun_dic=pred,
                                cierre=real_mayo+pred, real_jun_dic=real,
                                error_abs=abs(pred-real) if real is not None else None))
    return pruebas, ajustes


def correr(codigo):
    r = subprocess.run([sys.executable, "-B", str(Path(__file__).resolve()), codigo],
                       stdout=subprocess.PIPE, check=True)
    return json.loads(r.stdout)


def resumir(pruebas):
    historial = [r for r in pruebas if r["codigo"] != "ND" and int(r["anio"]) < 2026]
    filas = []
    for periodo in [*range(2021, 2026), "2021-2025"]:
        for estrategia in dict.fromkeys(r["estrategia"] for r in historial):
            casos = [r for r in historial if r["estrategia"] == estrategia and
                     (isinstance(periodo, str) or int(r["anio"]) == periodo)]
            error = sum(int(r["error_abs"]) for r in casos)
            real = sum(int(r["real_jun_dic"]) for r in casos)
            filas.append(dict(periodo=periodo, estrategia=estrategia, casos=len(casos),
                              mae=error/len(casos), wape_jun_dic_pct=100*error/real))
    guardar("metricas_ets_sarima.csv", filas)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        print(json.dumps(evaluar(sys.argv[1]), ensure_ascii=True))
    else:
        pruebas, ajustes = [], []
        with ThreadPoolExecutor(max_workers=6) as pool:
            for p, a in pool.map(correr, [f"{i:02d}" for i in range(1,26)]+["ND"]):
                pruebas.extend(p)
                ajustes.extend(a)
                print(p[0]["codigo"], flush=True)
        guardar("comparacion_ets_sarima.csv", pruebas)
        guardar("ajustes_ets_sarima.csv", ajustes)
        resumir(pruebas)
