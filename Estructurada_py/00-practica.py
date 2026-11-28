def modificar_numero(numero):
    numero = numero + 10
    print("Dentro de la función:", numero)


# variable
valor = 20

print("\nAntes de la pasar a la función:", valor)

modificar_numero(valor)

print("Después de la pasar a la función:", valor)
