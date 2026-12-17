def validar_registro(nombre, nota):

    if nombre.replace(" ", "").isalpha() == False:
        return False

    elif type(nota) not in (int, float):
        return False

    elif nota < 0 or nota > 10:
        return False

    else:
        return True
