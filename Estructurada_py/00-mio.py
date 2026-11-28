# Sistema de Gestión Académica
# Programación Estructurada - Segundo Nivel

estudiantes = [
    {"nombre": "Ana", "edad": 20, "carrera": "Software", "calificacion": 90},
    {"nombre": "Carlos", "edad": 19, "carrera": "Sistemas", "calificacion": 85},
    {"nombre": "Pedro", "edad": 22, "carrera": "Software", "calificacion": 78},
    {"nombre": "María", "edad": 21, "carrera": "Software", "calificacion": 95},
    {"nombre": "Ana", "edad": 20, "carrera": "Software", "calificacion": 90},
    {"nombre": "Luis", "edad": 18, "carrera": "Sistemas", "calificacion": 88},
    {"nombre": "Daniela", "edad": 19, "carrera": "Software", "calificacion": 92},
    {"nombre": "José", "edad": 23, "carrera": "Sistemas", "calificacion": 70}
]


def menu():
    print("\n========== SISTEMA DE GESTIÓN ACADÉMICA ==========")
    print("1. Registrar nuevo estudiante")
    print("2. Mostrar todos los estudiantes")
    print("3. Buscar estudiante por nombre")
    print("4. Filtrar estudiantes por carrera")
    print("5. Buscar estudiantes por edad y carrera")
    print("6. Mostrar estudiantes únicos")
    print("7. Consultar calificación por nombre")
    print("8. Mostrar estudiantes con nota mayor a 85")
    print("9. Calcular promedio de calificaciones")
    print("10. Mostrar estadísticas generales")
    print("11. Salir")


def pedir_edad():
    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad > 0:
                return edad
            else:
                print("La edad debe ser mayor a 0")
        except ValueError:
            print("Ingrese una edad válida")


def pedir_calificacion():
    while True:
        try:
            nota = float(input("Ingrese la calificación: "))
            if 0 <= nota <= 100:
                return nota
            else:
                print("La calificación debe estar entre 0 y 100")
        except ValueError:
            print("Ingrese una calificación válida")


def registrar_estudiante(estudiantes):
    print("\n=== Registrar estudiante ===")

    while True:
        nombre = input("Ingrese el nombre: ").strip()
        if nombre and all(letra.isalpha() or letra.isspace() for letra in nombre):
            break
        print("Ingrese un nombre válido")

    edad = pedir_edad()

    while True:
        carrera = input("Ingrese la carrera: ").strip()
        if carrera and all(letra.isalpha() or letra.isspace() for letra in carrera):
            break
        print("Ingrese una carrera válida")

    calificacion = pedir_calificacion()

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "carrera": carrera,
        "calificacion": calificacion
    }

    estudiantes.append(estudiante)
    print("Estudiante registrado correctamente")


def mostrar_registros(lista):
    if len(lista) == 0:
        print("No se encontraron estudiantes")
    else:
        for estudiante in lista:
            print("Nombre:", estudiante["nombre"],
                  "| Edad:", estudiante["edad"],
                  "| Carrera:", estudiante["carrera"],
                  "| Nota:", estudiante["calificacion"])


def mostrar_estudiantes(estudiantes):
    print("\n=== Lista de estudiantes ===")
    mostrar_registros(estudiantes)


def buscar_estudiante(estudiantes):
    nombre = input("Ingrese el nombre a buscar: ").strip()

    encontrados = [
        e for e in estudiantes
        if e["nombre"].lower() == nombre.lower()
    ]

    mostrar_registros(encontrados)
    print("Total encontrados:", len(encontrados))


def filtrar_carrera(estudiantes):
    carrera = input("Ingrese la carrera: ").strip()

    encontrados = [
        e for e in estudiantes
        if e["carrera"].lower() == carrera.lower()
    ]

    mostrar_registros(encontrados)
    print("Total encontrados:", len(encontrados))


def buscar_por_criterios(estudiantes):
    carrera = input("Ingrese la carrera: ").strip()
    edad = pedir_edad()

    encontrados = [
        e for e in estudiantes
        if e["carrera"].lower() == carrera.lower()
        and e["edad"] <= edad
    ]

    mostrar_registros(encontrados)
    print("Total encontrados:", len(encontrados))


def mostrar_unicos(estudiantes):
    nombres = set(e["nombre"] for e in estudiantes)

    print("\n=== Estudiantes únicos ===")
    for nombre in sorted(nombres):
        print(nombre)

    print("Total de estudiantes diferentes:", len(nombres))


def consultar_calificacion(estudiantes):
    notas = {}

    for e in estudiantes:
        notas[e["nombre"].lower()] = e["calificacion"]

    nombre = input("Ingrese el nombre: ").strip().lower()

    if nombre in notas:
        print("Calificación:", notas[nombre])
    else:
        print("Estudiante no encontrado")


def filtrar_calificaciones(estudiantes):
    encontrados = [
        e for e in estudiantes
        if e["calificacion"] > 85
    ]

    print("\n=== Estudiantes con nota mayor a 85 ===")
    mostrar_registros(encontrados)
    print("Total encontrados:", len(encontrados))


def calcular_promedio(estudiantes):
    if len(estudiantes) == 0:
        return 0

    suma = 0

    for e in estudiantes:
        suma += e["calificacion"]

    return suma / len(estudiantes)


def mostrar_estadisticas(estudiantes):
    print("\n=== Estadísticas generales ===")

    if len(estudiantes) == 0:
        print("No existen estudiantes registrados")
        return

    nombres = set(e["nombre"] for e in estudiantes)
    notas = [e["calificacion"] for e in estudiantes]

    print("Cantidad de registros:", len(estudiantes))
    print("Nombres únicos:", len(nombres))
    print("Nota máxima:", max(notas))
    print("Nota mínima:", min(notas))
    print("Promedio general:", round(calcular_promedio(estudiantes), 2))


def main():
    while True:
        menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_estudiante(estudiantes)

        elif opcion == "2":
            mostrar_estudiantes(estudiantes)

        elif opcion == "3":
            buscar_estudiante(estudiantes)

        elif opcion == "4":
            filtrar_carrera(estudiantes)

        elif opcion == "5":
            buscar_por_criterios(estudiantes)

        elif opcion == "6":
            mostrar_unicos(estudiantes)

        elif opcion == "7":
            consultar_calificacion(estudiantes)

        elif opcion == "8":
            filtrar_calificaciones(estudiantes)

        elif opcion == "9":
            promedio = calcular_promedio(estudiantes)
            print("Promedio general:", round(promedio, 2))

        elif opcion == "10":
            mostrar_estadisticas(estudiantes)

        elif opcion == "11":
            print("Gracias por utilizar el sistema")
            break

        else:
            print("Opción incorrecta, intente nuevamente")


main()
