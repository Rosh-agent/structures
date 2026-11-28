
# Sistema de rutas de Manabi

rutas = [
    {"ruta": "PL - M - C", "distancia": 203.7, "tiempo": 211},
    {"ruta": "PL - J - M - C", "distancia": 205.9, "tiempo": 237},
    {"ruta": "PL - J - P - R - C", "distancia": 190.6, "tiempo": 238},
    {"ruta": "PL - J - P - M - C", "distancia": 238.5, "tiempo": 292},
    {"ruta": "PL - M - R - C", "distancia": 213.7, "tiempo": 227},
    {"ruta": "PL - J - P - R - M - C", "distancia": 255, "tiempo": 316},
    {"ruta": "PL - J - M - R - C", "distancia": 215.9, "tiempo": 253},
    {"ruta": "PL - J - P - M - R - C", "distancia": 248.5, "tiempo": 308},
    {"ruta": "PL - M - P - R - C", "distancia": 231.4, "tiempo": 261},
    {"ruta": "PL - M - J - P - R - C", "distancia": 334.8, "tiempo": 338},
    {"ruta": "PL - J - M - P - R - C", "distancia": 233.6, "tiempo": 287}
]


def menu():
    print("\n===== Rutas de turismo =====")
    print("1. Mostrar todas las rutas")
    print("2. Consultar una ruta")
    print("3. Mostrar ruta mas corta")
    print("4. Mostrar ruta mas rapida")
    print("5. Mostrar ruta mas economica")
    print("6. Salir")


def mostrar_ruta(ruta):
    horas = ruta["tiempo"] // 60
    minutos = ruta["tiempo"] % 60
    costo = ruta["distancia"] * 0.10

    print("Recorrido:", ruta["ruta"])
    print("Distancia:", ruta["distancia"], "km")
    print("Tiempo:", horas, "h", minutos, "min")
    print("Costo: $", round(costo, 2))


def mostrar_todas():
    for i in range(len(rutas)):
        print("\nRuta", i + 1)
        mostrar_ruta(rutas[i])


def consultar_ruta():
    numero = int(input("Ingrese el numero de ruta (1-11): "))

    if numero >= 1 and numero <= len(rutas):
        mostrar_ruta(rutas[numero - 1])
    else:
        print("Ruta no encontrada")


def ruta_corta():
    menor = rutas[0]

    for ruta in rutas:
        if ruta["distancia"] < menor["distancia"]:
            menor = ruta

    print("\n===== RUTA MAS CORTA =====")
    mostrar_ruta(menor)


def ruta_rapida():
    menor = rutas[0]

    for ruta in rutas:
        if ruta["tiempo"] < menor["tiempo"]:
            menor = ruta

    print("\n===== RUTA MAS RAPIDA =====")
    mostrar_ruta(menor)


def ruta_economica():
    menor = rutas[0]

    for ruta in rutas:
        if ruta["distancia"] * 0.10 < menor["distancia"] * 0.10:
            menor = ruta

    print("\n===== RUTA MAS ECONOMICA =====")
    mostrar_ruta(menor)


def main():
    while True:
        menu()
        opcion = input("\nSeleccione una opcion: ")

        if opcion == "1":
            mostrar_todas()
        elif opcion == "2":
            consultar_ruta()
        elif opcion == "3":
            ruta_corta()
        elif opcion == "4":
            ruta_rapida()
        elif opcion == "5":
            ruta_economica()
        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion incorrecta")


main()
