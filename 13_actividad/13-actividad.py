import csv


import json


def leer_csv(archivo):
    datos = []

    with open(archivo, "r", newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            nombre = fila["nombre"]
            nota1 = float(fila["nota1"])
            nota2 = float(fila["nota2"])

            promedio = (nota1 + nota2) / 2

            datos.append({
                "nombre": nombre,
                "nota1": nota1,
                "nota2": nota2,
                "promedio": promedio
            })

    return datos


def escribir_json(archivo, datos):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)


def leer_json(archivo):
    with open(archivo, "r", encoding="utf-8") as f:
        datos = json.load(f)

    return datos


datos_csv = leer_csv("notas.csv")
print(datos_csv)

escribir_json("resultado.json", datos_csv)

datos_json = leer_json("resultado.json")

print("\n===== DATOS CONVERTIDOS =====")

for fila in datos_json:
    print("Nombre:", fila["nombre"])
    print("Nota 1:", fila["nota1"])
    print("Nota 2:", fila["nota2"])
    print("Promedio:", fila["promedio"])
    print()
