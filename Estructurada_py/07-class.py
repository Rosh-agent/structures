grafo = {
    "PL": {"J": 50, "M": 69}, "M": {"P": 70, "R": 90}, "J": {"P": 80, "C": 120}, "P": {"R": 60, "C": 100}, "R": {"C": 40}
}

rutas = []


def menu():
    print("\n ==== Rutas Turisticas Manabi ====")
    print("1. Mostrar todas las rutas")
    print("2. Buscar rutas entre ciudade y otra ciudad.")
    print("3. Bucar rutas entre una ciudad de por medio.")
    print("4. Mostrar ruta mas corta")
    print("5. Mostrar ruta mas rapida")
    print("6. Mostrar ruta mas economica")
    print("7. Salir")


def city():
    print("\nCiudades disponibles:")
    print("PL - Puerto Lopez "
          "J -Jipijapa - "
          "M - Manta "
          "P - Portoviejo "
          "R - Rocafuerte "
          "C - Chone")


def option():
    while True:
        op = input("ingrese una opción:").strip()

        if op == "":
            print("Error: opción Vacia")

        elif op.isdigit() == False:
            print("Error: La opción debe ser numerica")

        elif int(op) < 1 or int(op) > 7:
            print("Error: Ingrese solo opcion del 1 al 7.")

        else:
            return int(op)


def main():
    while True:
        menu()
        op = option()

        if op == "1":
            # mostrar_todas()
        elif op == "2":
            # consultar_ruta()
        elif op == "3":
            # ruta_corta()
        elif op == "4":
            # ruta_rapida()
        elif op == "5":
            # ruta_economica()
        elif op == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion incorrecta")


main()
