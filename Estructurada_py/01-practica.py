def agregar_calificacion(calificaciones):
    calificaciones.append(9)
    print("Dentro de la función:", calificaciones)


# variable con su lista de calificaciones
notas = [7, 8, 10]

print("\nAntes de la función:", notas)

agregar_calificacion(notas)

print("Después de la función:", notas)
