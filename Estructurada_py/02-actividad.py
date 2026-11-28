# solicitar al usuario cuatos numeros o cantidad desea ingresar.
# leer cada numero, idectificar cuales de ellos son pares obtener tanto catidad
# como la suma de los numeros pares.

print("=== Contador de numeros pares ===")

cantidad = int(input("Ingrese la cantidad de numeros que desea ingresar:"))

pares = 0
suma = 0

for i in range(cantidad):
    numero = int(input("Ingrese un número: "))

    if numero % 2 == 0:
        pares += 1
        suma += numero

print("Cantidad de números pares:", pares)
print("Suma de los números pares:", suma)
