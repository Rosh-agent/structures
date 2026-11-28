# Alumno: Jean Roger Chiquito Velasquez
# Fecha: 01/10/2026
# Curso: Segundo Nivel A
# Actividad 4: Sistema de cálculo de compra con descuento.

# Desarrolle un programa que solicite en el programa principal el nombre del producto, el precio unitario,
# la cantidad y el porcentaje de descuento. Organice la lógica utilizando funciones con parámetros y argumentos.
# Cree una función para calcular el subtotal, otra para calcular el valor del descuento, otra para obtener el total
# a pagar y una función para mostrar el resumen de la compra. Los resultados de los cálculos deben devolverse mediante return.

# Ejemplo de prueba: producto = Teclado, precio = 25.00, cantidad = 2, descuento = 10 %.
# El programa debe obtener subtotal = 50.00, descuento = 5.00 y total = 45.00.
def main():
    print("\n====Bienvenido al sistema de compras con descuento====")
    producto = input("\nIngrese el nombre del producto: ")
    precio = float(input("Ingrese el precio unitario del producto: "))
    cantidad = int(input("Ingrese la cantidad: "))
    descuento = float(input("Ingrese el (%) descuento (sin el símbolo %): "))

    subtotal = calcular_subtotal(precio, cantidad)
    valor_descuento = calcular_descuento(subtotal, descuento)
    total_a_pagar = calcular_total(subtotal, valor_descuento)

    mostrar_resumen(producto, precio, cantidad, subtotal,
                    valor_descuento, total_a_pagar)


def calcular_subtotal(precio, cantidad):
    return precio * cantidad


def calcular_descuento(subtotal, descuento):
    return subtotal * (descuento / 100)


def calcular_total(subtotal, valor_descuento):
    return subtotal - valor_descuento


def mostrar_resumen(producto, precio, cantidad, subtotal, valor_descuento, total_pagar):
    print("\n====Resumen de la compra====")
    print("Producto: ", producto)
    print("Precio unitario:", precio)
    print("Cantidad: ", cantidad)
    print("Subtotal: ", subtotal)
    print("Descuento: ", valor_descuento)
    print("Total a pagar: ", total_pagar)


main()
