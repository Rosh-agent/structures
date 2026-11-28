# Jean Roger Chiquito Velasquez Actividad 7
# Segundo Nivel A, Programacion Estructurada 2026/10/15
# Tarea 2.2 — Sistema de gestión y búsqueda avanzada de estudiantes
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
    print("=== Sistema de Calificaciones ===")
    print("1. Registrar nuevo estudiante")
    print("2. Mostrar todos los estudiantes")
    print("3. Buscar estudiante por nombre")
    print("4. Filtrar estudiantes por carrera")
    print("5. Buscar estudiantes por edad y carrera")
    print("6. Mostrar estudiantes únicos")
    print("7.Consultar calificación por nombre")
    print("8. Mostrar estudiantes con nota mayor a 85")
    print("9. Calcular promedio de calificaciones")
    print("10. Mostrar estadísticas generales")
    print("11. Salir")


def registrar_estudiantes(estudiantes):
    print("\n===Registro de Estudiante===")
    while True:
        nombre = input("ingrese Nombres: ").strip()
        if nombre.replace(" ", "").isalpha():
            break
        else:
            print("Error: ingrese nombre valido")

    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad > 0:
                break
            else:
                print("La edad debe ser mayor a 0")
        except ValueError:
            print("Ingrese una edad válida")

    while True:
        carrera = input("Ingrese la carrera: ").strip()
        if carrera.replace(" ", "").isalpha():
            break
        else:
            print("Error: ingrese una carrera correcta")

    while True:
        try:
            calificacion = float(input("Ingrese la calificación: "))
            if 0 <= calificacion <= 100:
                break
            else:
                print("Ingrese Calificacion entre 0 a 100")
        except ValueError:
            print("Ingrese calificacion validad")

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "carrera": carrera,
        "calificacion": calificacion,
    }

    estudiantes.append(estudiante)
    print("Estudiantes ingresado")


def mostrar_estudiantes(estudiantes):
    if len(estudiantes) == 0:
        print("No hay estuadiantes registrados")
    else:
        for estudiante in estudiantes:
            print("Nombre:", estudiante["nombre"],
                  "Edad:", estudiante["edad"],
                  "Carrera", estudiante["carrera"],
                  "Calificacion", estudiante["calificacion"]
                  )


def buscar_estudiante(estudiantes):
    nombre = input("Ingrese el nombre a buscar: ").strip()

    buscados = [
        e for e in estudiantes
        if e["nombre"].lower() == nombre.lower()
    ]
    mostrar_estudiantes(buscados)
    print("Estudiante encontrado:", len(buscados))


def filtrar_carrera(estudiantes):
    carrera = input("Ingrese la carrera a filtrar: ").strip()
    filtrados = [
        e for e in estudiantes
        if e["carrera"].lower() == carrera.lower()
    ]
    mostrar_estudiantes(filtrados)


def buscar_por_criterios(estudiantes):
    while True:
        try:
            edad = int(input("Ingrese la edad máxima: "))
            if edad > 0:
                break
            else:
                print("Ingrese una edad mayor a 0")
        except ValueError:
            print("Error: Ingrese solo números")
    carrera = input("Ingrese la carrera a buscar: ").strip()
    criterios = [
        e for e in estudiantes
        if e["edad"] <= edad and e["carrera"].lower() == carrera.lower()

    ]
    mostrar_estudiantes(criterios)


def mostrar_unicos(estudiantes):
    nombres = set(e["nombre"] for e in estudiantes)

    print("\n=== Nombres únicos ===")
    for nombre in nombres:
        print(nombre)
    print("Total de nombres únicos:", len(nombres))


def consultar_calificacion(estudiantes):
    notas = {}
    for e in estudiantes:
        notas[e["nombre"].lower()] = e["calificacion"]

    nombre = input("Ingrese el nombre del estudiante: ").strip().lower()
    if nombre in notas:
        print("calificación de", nombre, ":",
              notas[nombre])
    else:
        print("Estudiante no encontrado.")


def filtrar_calificaciones(estudiantes):
    filtrados = [
        e for e in estudiantes
        if e["calificacion"] > 85
    ]
    print("\n=== Estudiantes con calificación mayor a 85 ===")
    mostrar_estudiantes(filtrados)


def calcular_promedio(estudiantes):
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
        return
    suma = 0
    for e in estudiantes:
        suma += e["calificacion"]
    return suma / len(estudiantes)


def mostrar_estadisticas(estudiantes):
    print("\n=== Estadísticas Generales ===")

    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
        return
    nombre_estudiantes = set(e["nombre"] for e in estudiantes)
    calificaciones = [e["calificacion"] for e in estudiantes]

    print("Total de estudiantes registrados:", len(estudiantes))
    print("Total de estudiantes diferentes:", len(nombre_estudiantes))
    print("Calificacion maxima:", max(calificaciones))
    print("Calificacion minima:", min(calificaciones))
    print("Promedio General:", calcular_promedio(estudiantes))


def main():
    while True:
        menu()
        opcion = input("Ingrese la opción: ")

        if not opcion.isdigit():
            print("Error: Ingrese solo numeros")

        elif int(opcion) < 1 or int(opcion) > 11:
            print("Error: Solo se permiten opciones del 1 al 11")

        elif opcion == "1":
            registrar_estudiantes(estudiantes)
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
            print("Promedio General:", calcular_promedio(estudiantes))
        elif opcion == "10":
            mostrar_estadisticas(estudiantes)
        elif opcion == "11":
            print("Saliendo del Sistema, Buen día.")
            break
        else:
            print("Error: Opción invalidad")


main()


"""
1. ¿Qué ventajas ofrece la comprensión de listas frente a un recorrido tradicional con for para realizar búsquedas y filtros?
    la ventaha que ofrece la lista permite relaizar busquedas y utilixar filtos con menos lineas de codigo
    es una forma mas eficiente y mas precisa para poder recorrer una lista y poder filtrar los datos que se necesitan.

2. ¿Por qué un conjunto permite identificar estudiantes únicos, pero no resulta apropiado para acceder a ellos mediante índices?
    por que el conjuntos set lo que hace es sutituir los datos repetidos ejmplo en estudiantes que tengamos dos juan solo mostra uno.
3. Si existen dos registros de Ana con calificaciones diferentes, ¿qué sucede al construir un diccionario utilizando el nombre como clave?
    al construir un diccionario utilizando el nombre como clave, si existen dos registros de Ana con calificaciones diferentes, 
    el diccionario solo conservará la última calificación asociada a Ana.
4. ¿Qué estructura de datos utilizaría para consultar rápidamente la calificación de un estudiante mediante un código único? Justifique su respuesta considerando la eficiencia de búsqueda.
    Se utiliza un diccionario para permitir guarda el codigo unico de calificaicon con valor, de esta manera se pude consultar directamente la calificacion.
5. ¿Por qué es conveniente implementar funciones que reciban parámetros y retornen resultados en lugar de utilizar únicamente funciones que impriman información?
    porque las funciones que reciben parametros y retornan resultados permiten reutilizar el codigo y poder hacer pruebas unitarias, 
    ademas de que permite separar la logica de negocio de la presentacion de datos.

"""
