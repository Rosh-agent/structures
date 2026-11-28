"""
cantidad = int(input("Ingrese la cantidad de numeros que desea ingresar: "))
suma_pares = 0
contador_pares = 0

for i in range(cantidad):
    numero = int(input(f"Ingrese el numero {i + 1}: "))
    if numero % 2 == 0:
        suma_pares += numero
        contador_pares += 1

print("\nCantidad de numeros pares:", contador_pares)
print("Suma de los numeros pares:", suma_pares)
"""

# solicitar al usuario cuatos numeros o cantidad desea ingresar.
# leer cada numero, idectificar cuales de ellos son pares obtener tanto catidadz
# como la suma de los numeros pares.

print("=== Contador de numeros pares ===")

cantidad = int(input("Ingrese la cantidad de numeros que desea ingresar:"))

pares = 0
suma = 0

for i in range(1, cantidad + 1):
    numero = int(input("Ingrese un número: "))

    if numero % 2 == 0:
        pares += 1
        suma += numero

print("Cantidad de números pares:", pares)
print("Suma de los números pares:", suma)
