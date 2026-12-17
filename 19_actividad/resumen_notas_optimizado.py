import csv
from pathlib import Path
from statistics import mean
from time import perf_counter


def cargar_registros():
    ruta = Path(__file__).with_name("notas_optimizacion.csv")
    with ruta.open(encoding="utf-8", newline="") as archivo:
        return [(fila["curso"], float(fila["nota"])) for fila in csv.DictReader(archivo)]


def resumir_por_curso(registros):
    cursos = {}
    resumen = {}

    for curso, nota in registros:

        if curso not in cursos:
            cursos[curso] = []

        cursos[curso].append(nota)

    for curso in cursos:
        notas = cursos[curso]
        resumen[curso] = (len(notas), sum(notas) / len(notas))

    return resumen


if __name__ == "__main__":
    registros = cargar_registros()
    tiempos = []
    for _ in range(5):
        inicio = perf_counter()
        resumen = resumir_por_curso(registros)
        tiempos.append(perf_counter() - inicio)

    for curso, (cantidad, promedio) in sorted(resumen.items()):
        print(f"{curso}: {cantidad} notas, promedio {promedio:.2f}")
    print("Tiempos (ms):", ", ".join(f"{t * 1000:.3f}" for t in tiempos))
    print(f"Tiempo promedio: {mean(tiempos) * 1000:.3f} ms")
