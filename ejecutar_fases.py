"""Demostración ejecutable de las seis fases CRISP-DM para un territorio."""

import argparse
import gzip
import json
import math
import pickle
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
F2 = ROOT / "Fase_02_Comprension_Datos"
F3 = ROOT / "Fase_03_Preparacion_Datos" / "datos_preparados"
F4 = ROOT / "Fase_04_Modelado"
F5 = ROOT / "Fase_05_Evaluacion"
F6 = ROOT / "Fase_06_Despliegue"
sys.path.insert(0, str(F4 / "programacion"))
from consultar_modelo import consult, identify, listing, read_csv, sha


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def heading(number, title, pause):
    if pause and number > 1:
        input("\nPulsa Enter para pasar a la siguiente fase. ")
    print(f"\n[{number}/6] {title}", flush=True)


def same_series(row, selection):
    return (row["nivel"], row["id_serie"]) == (selection["nivel"], selection["id_serie"])


def evaluate(rows):
    absolute_error = sum(abs(float(r["pronostico"]) - int(r["real"])) for r in rows)
    total = sum(int(r["real"]) for r in rows)
    coverage = sum(
        float(r["limite_inferior_95"]) <= int(r["real"]) <= float(r["limite_superior_95"])
        for r in rows
    )
    return 100 * absolute_error / total, absolute_error / len(rows), 100 * coverage / len(rows)


def deployment(selection, history):
    from modelos_pronostico import huella_historia, pronosticar

    meta = load_json(F6 / "configuracion/modelos_demostracion.json")
    model = next(m for m in meta["modelos"] if same_series(m, selection))
    artifact = F6 / model["archivo_modelo"]
    if sha(artifact) != model["sha256_modelo"]:
        raise ValueError("La huella del modelo de despliegue no coincide.")
    with gzip.open(artifact, "rb") as stream:
        bundle = pickle.load(stream)
    if bundle["origen"] != meta["origen"] or huella_historia(history) != model["sha256_historia"]:
        raise ValueError("El modelo de despliegue y la serie preparada no corresponden.")
    rows = sorted(
        (r for r in read_csv(F6 / "datos/pronosticos_demostracion.csv") if same_series(r, selection)),
        key=lambda r: int(r["horizonte"]),
    )
    if len(rows) != 6:
        raise ValueError("Se esperaban seis meses en la demostración.")
    result = pronosticar(bundle, 6, semilla=model["semilla"], repeticiones=2000)
    columns = ("pronostico", "limite_inferior", "limite_superior")
    for key, csv_key in zip(columns, ("pronostico", "limite_inferior_95", "limite_superior_95")):
        if len(result[key]) != len(rows) or any(
            not math.isclose(float(value), float(row[csv_key]), rel_tol=1e-10, abs_tol=1e-8)
            for value, row in zip(result[key], rows)
        ):
            raise ValueError("El pronóstico reproducido difiere del entregado.")
    print(f"Modelo aplicado: {bundle['configuracion']['id']} | Origen: {meta['origen']} | Historia: {len(history)} meses")
    print("Mes       Pronóstico    Inferior 95 %    Superior 95 %")
    for row, point, low, high in zip(rows, *(result[key] for key in columns)):
        print(f"{row['fecha_mes'][:7]} {point:12.2f} {low:16.2f} {high:16.2f}")
    print("Demostración histórica sin observados del horizonte. El tablero se abre con Abrir_proyecto.cmd.")


def run(selection, pause):
    heading(1, "Comprensión del negocio", pause)
    print(f"Ámbito: {selection['departamento']} ({selection['id_serie']}).")
    print("Objetivo: estimar seis conteos mensuales de nacidos vivos registrados por domicilio materno.")
    print("Criterio de comparación: error frente a REF_12, que repite el mismo mes del año anterior.")

    heading(2, "Comprensión de los datos", pause)
    profile = load_json(F2 / "perfil_datos.json")
    print(f"Perfil entregado del CNV: {profile['registros']:,} registros y {len(profile['variables'])} campos.")
    print(f"Cobertura: {profile['primer_mes']} a {profile['ultimo_mes']}.")
    print(f"Domicilio desconocido: {profile['territorio_desconocido']:,} registros. "
          f"Anomalías de estructura: {profile['anomalias_estructura']:,}.")
    print("Se lee el perfil previamente calculado. El análisis desde registros requiere el CSV original.")

    heading(3, "Preparación de los datos", pause)
    panel = "serie_nacional.csv" if selection["nivel"] == "nacional" else "panel_departamental.csv"
    history = sorted(
        (r for r in read_csv(F3 / panel) if r["id_serie"] == selection["id_serie"]),
        key=lambda r: r["fecha_mes"],
    )
    protocol = load_json(F3 / "protocolo_temporal.json")
    print("Entrada preparada: año, mes y domicilio materno agregados en conteos mensuales.")
    print("Los domicilios desconocidos se conservan en el nacional y se contabilizan aparte del panel territorial.")
    print(f"Serie leída: {len(history)} meses. Últimos tres conteos:")
    for row in history[-3:]:
        print(f"  {row['fecha_mes'][:7]}  {int(row['nacidos_vivos']):,}")
    print("Ventana      Origen    Horizonte   Historia (meses)  Uso")
    for window in protocol["ventanas"]:
        print(f"{window['codigo']:12} {window['origen']}   {window['horizonte']:9}   "
              f"{window['meses_historia']:16}  {window['uso']}")

    heading(4, "Modelado", pause)
    candidates = [
        r for r in read_csv(F4 / "resultados/comparacion_candidatos_2024.csv")
        if same_series(r, selection)
    ]
    print("Comparación guardada con los dos semestres de validación de 2024.")
    print("Candidato      Ventanas válidas   Elegible    WAPE (%)")
    for row in candidates:
        wape = f"{float(row['wape']):.2f}" if row["wape"] else "—"
        eligible = "Sí" if row["elegible"] == "True" else "No"
        print(f"{row['candidato']:14} {row['ventanas_correctas']:>16}   {eligible:8} {wape:>9}")
    print("Ejecutando el ajuste guardado de diciembre de 2024...", flush=True)
    data = consult(selection["id_serie"])
    print(f"Modelo: {data['modelo']}. {data['explicacion']}")
    print(f"Motivo: {data['motivo_seleccion']}. Historia: {data['historia']} ({data['meses_entrenamiento']} meses).")
    if data["detalle_respaldo"]:
        print(f"Respaldo aplicado: {data['detalle_respaldo']}")
    print("Mes       Pronóstico    Inferior 95 %    Superior 95 %")
    for row in data["predicciones"]:
        print(f"{row['mes']} {row['pronostico']:12.2f} {row['inferior_95']:16.2f} {row['superior_95']:16.2f}")
    print("Se comprobó la reproducción de los seis puntos y sus intervalos nominales.")

    heading(5, "Evaluación", pause)
    rows = [
        r for r in read_csv(F5 / "predicciones/evaluacion_2025_y_contraste_2026.csv")
        if same_series(r, selection)
    ]
    print("Mes       Observado    Pronóstico    Error absoluto")
    for row in data["predicciones"]:
        observed = row["observado"]
        print(f"{row['mes']} {observed:9} {row['pronostico']:13.2f} "
              f"{abs(row['pronostico'] - observed):17.2f}")
    print("WAPE = 100 × error absoluto acumulado / total observado. MAE = error absoluto medio.")
    for label, year in (("Prueba 2025", "2025"), ("Contraste enero–mayo de 2026", "2026")):
        print(label)
        for strategy in ("seleccion", "referencia"):
            subset = [r for r in rows if r["fecha_mes"].startswith(year) and r["estrategia"] == strategy]
            expected = 12 if year == "2025" else 5
            if len(subset) != expected:
                raise ValueError(f"{label}: se esperaban {expected} observaciones por estrategia.")
            wape, mae, coverage = evaluate(subset)
            print(f"  {strategy:10} {len(subset):2} meses | WAPE {wape:.2f} % | "
                  f"MAE {mae:.2f} | Cobertura {coverage:.2f} %")

    heading(6, "Despliegue", pause)
    deployment(selection, history)
    print("\nRecorrido completado.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--territorio", help="Nombre o código, por ejemplo Moquegua, 18 o PE.")
    parser.add_argument("--pausa", action="store_true", help="Espera Enter antes de avanzar de fase.")
    parser.add_argument("--listar", action="store_true", help="Muestra los ámbitos disponibles.")
    args = parser.parse_args()
    if args.listar:
        listing()
        return 0
    try:
        territory = args.territorio
        if territory is None:
            listing()
            territory = input("\nTerritorio [Moquegua]: ").strip() or "Moquegua"
        run(identify(territory), args.pausa)
    except (EOFError, ImportError, OSError, RuntimeError, ValueError) as exc:
        print(f"No se pudo completar el recorrido: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
