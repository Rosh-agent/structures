def suma_iterativa(n):
    suma = 0

    for i in range(1, n + 1):
        suma += i

    return suma


def suma_recursiva(n):
    if n == 0:
        return 0

    return n + suma_recursiva(n - 1)


for n in [0, 1, 5, 10]:
    print("\nNumero:", n)
    print("Iterativa:", suma_iterativa(n))
    print("Recursiva:", suma_recursiva(n))
