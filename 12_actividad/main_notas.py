import csv

import json


def leer_csv(archivo):
    datos = []

    with open(archivo, "r", newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            datos.append(fila)

    return datos


def escribir_json(archivo, datos):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)


def leer_json(archivo):
    with open(archivo, "r", encoding="utf-8") as f:
        datos = json.load(f)

    return datos


def comparar(datos_csv, datos_json):
    print("Cantidad CSV:", len(datos_csv))
    print("Cantidad JSON:", len(datos_json))

    print("Misma cantidad:", len(datos_csv) == len(datos_json))

    if len(datos_csv) == len(datos_json) and len(datos_csv) > 0:
        for i in range(len(datos_csv)):
            print("\nRegistro:", i + 1)

            print("Mismos campos:",
                  datos_csv[i].keys() == datos_json[i].keys())

            print("Mismos valores:",
                  datos_csv[i] == datos_json[i])

    elif len(datos_csv) == 0 and len(datos_json) == 0:
        print("No existen campos ni valores para comparar")


datos_csv = leer_csv("notas.csv")
# print(datos_csv)

escribir_json("notas.json", datos_csv)

datos_json = leer_json("notas.json")

print("Datos CSV:", datos_csv)
print("Datos JSON:", datos_json)
comparar(datos_csv, datos_json)


print("\n===== PRUEBA CSV VACIO =====")

datos_csv = leer_csv("vacio.csv")

escribir_json("vacio.json", datos_csv)

datos_json = leer_json("vacio.json")

comparar(datos_csv, datos_json)
