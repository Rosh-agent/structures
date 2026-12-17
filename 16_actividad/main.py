# Se reliza esta funcion para validar los 10 errores, rojo para que falle

"""
def validar_registro(nombre, nota):
    pass
"""

# verde para que pase lo minimoo

"""
def validar_registro(nombre, nota):

    if nombre.strip() == "":
        return False

    if nombre.replace(" ", "").isalpha() == False:
        return False

    if type(nota) != int and type(nota) != float:
        return False

    if nota < 0 or nota > 10:
        return False

    return True
"""
# por utimo relaizmos el refactor para no se rompa facill


def validar_registro(nombre, nota):

    if nombre.replace(" ", "").isalpha() == False:
        return False

    elif type(nota) not in (int, float):
        return False

    elif nota < 0 or nota > 10:
        return False

    else:
        return True
