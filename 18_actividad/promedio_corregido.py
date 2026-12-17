import csv
import sys
from pathlib import Path


def leer_notas(ruta):
    notas = []
    with ruta.open(encoding="utf-8", newline="") as archivo:
        for numero, fila in enumerate(csv.DictReader(archivo), start=2):
            # agrafgamos esta linea para comprobras qie valor se reciben  print("Valor recibido:", repr(fila["nota"]))
            try:
                notas.append(float(fila["nota"]))
            except ValueError:
                print(f"Error en la fila {numero}: Nota inválida.")
                continue  # Ignorar valores no numeicos

    return notas


def calcular_promedio(notas):
    # p´rubas de depuración
    # print("Lista de notas:", notas)
    # print("Cantidad de notas:", len(notas))

    return sum(notas) / len(notas)


"""
if __name__ == "__main__":
    nombre_csv = sys.argv[1] if len(sys.argv) > 1 else "notas_validas.csv"
    ruta = Path(__file__).with_name(nombre_csv)
    promedio = calcular_promedio(leer_notas(ruta))
    print(f"Promedio: {promedio:.2f}")
"""
if __name__ == "__main__":
    nombre_csv = sys.argv[1] if len(sys.argv) > 1 else "notas_validas.csv"
    ruta = Path(__file__).with_name(nombre_csv)

    notas = leer_notas(ruta)

    if len(notas) == 0:
        print("No existen notas válidas.")
    else:
        promedio = calcular_promedio(notas)
        print(f"Promedio: {promedio:.2f}")
