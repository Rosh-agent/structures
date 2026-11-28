def modifica_lista(lista):
    lista.append(4)
    print("Después de modificar:", lista)

    lista = [10, 20, 30]
    print("Después de reasignar:", lista)


# variable
numeros = [1, 2, 3]

print("\nLista original:", numeros)

modifica_lista(numeros)

print("Lista fuera de la función:", numeros)
