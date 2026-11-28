# Jean Roger Chiquito Velasquez Actividad 6
# Segundo Nivel A, Programacion Estructurada 2026/10/8
# Tarea 2.2 — Comparación de listas, conjuntos y diccionarios en Python
"""
estudinates = [
    ("Ana", 90),
    ("Carlos", 85),
    ("Pedro", 78),
    ("María", 95),
    ("Ana", 90)
]

calificaciones = {
    "Ana": 90,
    "Carlos": 85,
    "Pedro": 78,
    "María": 95,
    "Ana": 90
}
print(calificaciones)
# conjunto ana reemplaza el ultimo por el primero

nombres = {"Roberto", "Jose", "Trinity", "Juana", "Roger"}
nombres.add("Luis")
print(nombres)
"""
nombres = ["Ana", "Pedro", "Carlos", "Ana"]
unicos = set(nombres)
print(nombres[1])
print(len(nombres))
print(len(unicos))
print("Pedro" in unicos)
