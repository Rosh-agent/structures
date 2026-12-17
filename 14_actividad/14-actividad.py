import pandas as pd
import logging

logging.basicConfig(
    filename="errores.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def leer_excel(archivo, hoja):
    try:
        datos = pd.read_excel(archivo, sheet_name=hoja)

        if "nota" not in datos.columns:
            raise KeyError("Falta la columna nota")

    except FileNotFoundError:
        print("Error: archivo inexistente:", archivo)
        logging.error("FileNotFoundError: %s", archivo)

    except KeyError as e:
        print("Error:", e)
        logging.error("KeyError: %s", e)

    except ValueError as e:
        print("Error de carga:", e)
        logging.error("ValueError: %s", e)

    else:
        print("Archivo cargado correctamente.")

        for i in range(len(datos)):
            try:
                nota = float(datos.loc[i, "nota"])

                if pd.isna(nota):
                    raise ValueError("Nota vacía")

                print(f"Fila {i + 2}: {nota}")

            except ValueError as e:
                print(f"Error en fila {i + 2}: {e}")
                logging.error(
                    "Fila %s - ValueError: %s", i + 2, e
                )


print("===== PRUEBA 1 =====")
leer_excel("notas.xlsx", "Notas")

print("\n===== PRUEBA 2 =====")
leer_excel("inexistente.xlsx", "Notas")

print("\n===== PRUEBA 3 =====")
leer_excel("notas.xlsx", "Prueba_invalida")
