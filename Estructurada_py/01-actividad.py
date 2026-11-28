# Ingresar una nota que puede ser con decimales, y le van a mostar si aprueba o reprueba
# en el caso de tener nota mayor a 9.5 deb felicitarle ademas por ser un estudiantes destacado.
# psedocodigo
# codigo
print("=== Validadcion de nota ===")

nota = float(input("Ingrese una nota: "))

if nota >= 9.5:
    print("\nUsted esta, Aprobado)")
    print("Felicitaciones usted es un estudiante destacado")
elif nota >= 7:
    print("\nUsted esta, Aprobado)")
    print("Estudiante Regular")
else:
    print("\nUsted esta, Reprobado")

"""
Algoritmo validarnota

    Definir nota Como Real

    Escribir "=== Validación de nota ==="
    Escribir "Ingrese una nota:"
    Leer nota

    Si nota >= 9.5 Entonces
        Escribir "Usted está aprobado"
        Escribir "Felicitaciones, usted es un estudiante destacado"
    Sino
        Si nota >= 7 Entonces
            Escribir "Usted está aprobado"
            Escribir "Estudiante regular"
        Sino
            Escribir "Usted está reprobado"
        FinSi
    FinSi

FinAlgoritmo
"""
