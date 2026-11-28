# Jean Roger Chiquito Velasquez Actividad 5
# Segundo Nivel A, Programacion Estructurada 2026/10/8
# === Sistema de Calificaciones ===
# 1. Registrar calificación
# 2. Mostrar calificaciones
# 3. Mostrar cantidad
# 4. Mostrar aprobados y reprobados
# 5. Eliminar calificación
# 6. Salir
def menu():
    print("=== Sistema de Calificaciones ===")
    print("1. Registrar calificación")
    print("2. Mostrar calificaciones")
    print("3. Mostrar cantidad de calificaciones")
    print("4. Mostrar aprobados y reprobados")
    print("5. Eliminar calificación")
    print("6. Salir")


def opcion():
    while True:
        op = input("ingrese una opción:").strip()
        if op == "":
            print("Error: opción Vacia")
        elif op.isdigit() == False:
            print("Error: La opción debe ser numerica")
        elif int(op) < 1 or int(op) > 6:
            print("Error: Ingrese solo opcion del 1 al 6.")
        else:
            return int(op)


def valida_calificacion():
    while True:
        calificacion = input("Ingrese calificación: ").strip()
        if calificacion == "":
            print("Error: Campo no puede estar Vació")

        elif calificacion.replace('.', '', 1).isdigit() == False:
            print("Error: La calificación debe ser numerica")

        elif float(calificacion) < 0 or float(calificacion) > 10:
            print("Error: La calificación es entre 0.00 y 10.00")

        else:
            return float(calificacion)


def ingreso_calificacion(calificaciones):
    print("\n=== Registrar calificación ===")
    calificacion = valida_calificacion()
    calificaciones.append(calificacion)
    print("Calificación registrada correctamente.")


def mostrar_calificaciones(calificaciones):
    if len(calificaciones) == 0:
        print("No exite registro de calificaciones.")
    else:
        print("=== Calificaciones Registradas ===")
        for i in range(len(calificaciones)):
            print(i + 1, "calificaciones:", calificaciones[i])


def retorno():
    while True:
        print("\n=== ¿Qué desea realizar? ===")
        print("1. Repetir operación")
        print("2. Volver al menú principal")

        op = input("Ingrese una opción: ").strip()
        if op == "":
            print("Error: opción Vacia")
        elif op.isdigit() == False:
            print("Error: La opción debe ser numerica")
        elif int(op) < 1 or int(op) > 2:
            print("Error: Ingrese solo opcion del 1 al 2.")
        else:
            return int(op)


def mostrar_cantidad(calificaciones):
    return len(calificaciones)


def mostrar_apr_rep(calificaciones):
    aprobados = []
    reprobados = []
    for calificacion in calificaciones:
        if calificacion >= 7.00:
            aprobados.append(calificacion)
        else:
            reprobados.append(calificacion)
    print("\n=== Aprobados y Reprobados ===")

    print("Calificaciones aprobadas:", aprobados)
    print("Cantidad de aprobados:", len(aprobados))

    print("Calificaciones reprobadas:", reprobados)
    print("Cantidad de reprobados:", len(reprobados))


def eliminar_calificacion(calificaciones):
    if len(calificaciones) == 0:
        print("No exite registro de calificaciones.")
    else:
        print("=== Eliminar calificación ===")
        print("1. Eliminar por calificación")
        print("2. Eliminar por indice ")
        while True:
            op = input("Ingrese una opción: ")
            if op == "":
                print("Error: opción Vacia")

            elif op.isdigit() == False:
                print("Error: La opción debe ser numerica")

            elif int(op) < 1 or int(op) > 2:
                print("Error: Ingrese solo opcion del 1 al 2.")

            elif int(op) == 1:
                calificacion = valida_calificacion()

                if calificacion in calificaciones:
                    calificaciones.remove(calificacion)
                    print("Calificación eliminada correctamente.")
                else:
                    print("Calificación no encontrada.")

                return

            elif int(op) == 2:
                mostrar_calificaciones(calificaciones)

                while True:
                    indice = input(
                        "Ingrese el índice de la calificación a eliminar: ")
                    if indice == "":
                        print("Error: opción Vacia")

                    elif indice.isdigit() == False:
                        print("Error: La opción debe ser numerica")

                    elif int(indice) < 1 or int(indice) > len(calificaciones):
                        print("Error: Ingrese un índice válido.")

                    else:
                        calificaciones.pop(int(indice) - 1)
                        print("Calificación eliminada correctamente.")
                        return
            else:
                print("Opción inválida. Por favor, ingrese una opción válida.")


def main():
    calificaciones = []

    while True:
        menu()
        select_op = opcion()

        match select_op:
            case 1:
                while True:
                    ingreso_calificacion(calificaciones)
                    if retorno() == 2:
                        break
            case 2:
                while True:
                    mostrar_calificaciones(calificaciones)
                    if retorno() == 2:
                        break
            case 3:
                while True:
                    print("=== Cantidad de Calificaciones ===")
                    print("Total de calificaciones:",
                          mostrar_cantidad(calificaciones))
                    if retorno() == 2:
                        break
            case 4:
                while True:
                    mostrar_apr_rep(calificaciones)
                    if retorno() == 2:
                        break
            case 5:
                while True:
                    eliminar_calificacion(calificaciones)
                    if retorno() == 2:
                        break
            case 6:
                print("Saliendo del programa...")
                break


main()
