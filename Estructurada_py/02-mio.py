def contar(numero):
    if numero == 0:
        return

    contar(numero - 1)
    print(numero)


contar(3)


def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(3))


def suma_iterativa(n):
    suma = 0

    for i in range(1, n + 1):
        suma += i

    return suma


print(suma_iterativa(4))


def suma_recursiva(n):
    if n == 0:
        return 0

    return n + suma_recursiva(n - 1)


print(suma_recursiva(3))


def suma_recursiva(n):
    if n == 0:
        return 5

    return n + suma_recursiva(n - 1)


print(suma_recursiva(3))


def factorial_iterativo(n):
    resultado = 1

    for i in range(1, n + 1):
        resultado *= i

    return resultado


print(factorial_iterativo(5))


def factorial(n):
    return n * factorial(n - 1)


print(factorial(5))
