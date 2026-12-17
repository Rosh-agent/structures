import pandas as pd
import logging

logging.basicConfig(
    filename="errores.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def leer_excel(archivo):
    try:
        datos = pd.read_excel(archivo)

        columnas = ["nombre", "nota"]

        for columna in columnas:
            if columna not in datos.columns:
                raise KeyError(f"Falta la columna {columna}")

    except FileNotFoundError:
        print("Error: archivo inexistente")
        logging.error(
            "Archivo %s - Regla: existencia - Archivo no encontrado",
            archivo
        )

    except KeyError as e:
        print("Error:", e)
        logging.error(
            "Archivo %s - Regla: columnas obligatorias - %s",
            archivo, e
        )

    else:
        print("Archivo cargado correctamente")
        return datos


def validar_registros(datos):
    aceptados = []
    rechazados = 0

    for i in range(len(datos)):
        nombre = datos.loc[i, "nombre"]
        nota = datos.loc[i, "nota"]

        try:
            regla = "Campo obligatorio"

            if pd.isna(nombre) or pd.isna(nota):
                raise ValueError("Campo obligatorio ausente")

            regla = "Tipo de dato del nombre"

            if not isinstance(nombre, str) or nombre.strip() == "":
                raise ValueError("Nombre inválido")

            regla = "Tipo de dato de la nota"
            nota = float(nota)

            regla = "Rango de la nota"

            if nota < 0 or nota > 10:
                raise ValueError("Nota fuera del rango permitido")

            aceptados.append({"nombre": nombre, "nota": nota})

        except ValueError as e:
            rechazados += 1
            print(f"Error en fila {i + 2}: {e}")

            logging.error(
                "Fila %s - Regla: %s - Motivo: %s",
                i + 2, regla, e
            )

    return aceptados, rechazados


# datos = leer_excel("notas.xlsx")
# print(datos)

datos = leer_excel("notas.xlsx")

if datos is not None:
    aceptados, rechazados = validar_registros(datos)

    print("\n===== REGISTROS ACEPTADOS =====")

    for registro in aceptados:
        print(f"Nombre: {registro['nombre']}")
        print(f"Nota: {registro['nota']}")
        print()

    print("===== RESUMEN FINAL =====")
    print("Total leído:", len(datos))
    print("Aceptados:", len(aceptados))
    print("Rechazados:", rechazados)

    if len(datos) == len(aceptados) + rechazados:
        print("Comprobación: Los totales coinciden")
    else:
        print("Error: Los totales no coinciden")
