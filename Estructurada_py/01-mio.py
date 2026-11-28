
# Calificaciones de 4 estudiantes en 3 asignaturas
calificaciones = [
    [8.5, 7.2, 9.1],  # Estudiante 1
    [6.8, 8.7, 7.5],  # Estudiante 2
    [9.2, 8.8, 9.6],  # Estudiante 3
    [7.1, 6.9, 8.3]   # Estudiante 4
]

# Calcular promedio por estudiante
for i, estudiante in enumerate(calificaciones):
    promedio = sum(estudiante) / len(estudiante)
    print(f"Estudiante {i+1}: {promedio:.2f}")

# Calcular promedio por asignatura
num_asignaturas = len(calificaciones[0])

for j in range(num_asignaturas):
    suma_asignatura = sum(
        calificaciones[i][j]
        for i in range(len(calificaciones))
    )
    promedio_asignatura = suma_asignatura / len(calificaciones)
    print(f"Asignatura {j+1}: {promedio_asignatura:.2f}")
