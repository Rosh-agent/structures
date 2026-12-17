import csv
import sys
from pathlib import Path


def leer_notas(ruta):
    notas = []
    with ruta.open(encoding="utf-8", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            notas.append(float(fila["nota"]))
    return notas


def calcular_promedio(notas):
    return sum(notas) / len(notas)


if __name__ == "__main__":
    nombre_csv = sys.argv[1] if len(sys.argv) > 1 else "notas_validas.csv"
    ruta = Path(__file__).with_name(nombre_csv)
    promedio = calcular_promedio(leer_notas(ruta))
    print(f"Promedio: {promedio:.2f}")
