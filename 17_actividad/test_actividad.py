from main import validar_registro


def test_registro_valido():
    assert validar_registro("Ana", 8) == True


def test_registro_decimal():
    assert validar_registro("María José", 8.5) == True


def test_limite_inferior():
    assert validar_registro("Ana", 0) == True


def test_limite_superior():
    assert validar_registro("Ana", 10) == True


def test_nota_negativa():
    assert validar_registro("Ana", -1) == False


def test_nota_superior():
    assert validar_registro("Ana", 11) == False


def test_nombre_vacio():
    assert validar_registro("", 8) == False


def test_nombre_espacios():
    assert validar_registro("   ", 8) == False


def test_nombre_numerico():
    assert validar_registro("Ana123", 8) == False


def test_nota_texto():
    assert validar_registro("Ana", "hola") == False
