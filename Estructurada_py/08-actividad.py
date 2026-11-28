"""
ventas = [
    [120, 150, 180],
    [200, 130, 170],
    [90, 160, 140],
    [180, 210, 190]
]
print(ventas[2][1])

ventas[0][0] = 160

# print(ventas)

fila = len(ventas)
columna = len(ventas[0])

print("Filas:", fila)
print("Columnas:", columna)
"""
ventas = [
    [160, 150, 180],
    [200, 130, 170],
    [90, 160, 140],
    [180, 210, 190]
]
"""
for i in range(len(ventas)):
    for j in range(len(ventas[i])):
        print(ventas[i][j])
"""
"""
for i in range(len(ventas)):
    total = 0
    for j in range(len(ventas[i])):
        total += ventas[i][j]
    print("Vendedor", i + 1, ":", total)
"""
total_ventas = 0

for i in range(len(ventas)):
    for j in range(len(ventas[i])):
        total_ventas += ventas[i][j]

print("Total general:", total_ventas)


ventas = [
    [120, 150, 180],
    [200, 130, 170],
    [90, 160, 140],
    [180, 210, 190]
]
total = 0
for i in range(len(ventas)):
    for j in range(len(ventas[i])):
        total += ventas[i][j]
print(total)
