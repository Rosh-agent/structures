# Ing. Jean Roger Chiquito Velasquez
# Actividad 3: Sistema básico de control de ventas
# Fecha: 01/10/2026
# Sistema básico de control de ventas.
# Desarrolle en Python un programa organizado mediante funciones, sin utilizar parámetros ni argumentos.
# El sistema debe solicitar el nombre de un producto, su precio y la cantidad comprada; calcular el subtotal;
# mostrar un resumen de la venta; y finalmente mostrar un mensaje de cierre.
# Debe existir una función para registrar y calcular la venta y otra función para mostrar el mensaje final.
# Utilice return para recuperar el subtotal calculado.

def main():
    producto = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio del producto: "))
    cantidad = int(input("Ingrese la cantidad comprada: "))

    subtotal = precio * cantidad

    print("\nResumen de la venta:")
    print("Producto:", producto)
    print("Precio unitario:", precio)
    print("Cantidad comprada:", cantidad)
    print("Subtotal:", subtotal)

    return subtotal


def saludo_final():
    print("\nGracias por su compra en madlovein. Que tenga un buen día.")


# Llamada a la funcion principal
print("\n====Bienvenido al Sistema de control de ventas madlovein====")
subtotal = main()
# Llamada a la funcion de saludo final
saludo_final()
print("El subtotal de su compra es:", subtotal)
