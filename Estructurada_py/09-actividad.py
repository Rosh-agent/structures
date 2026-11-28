# Jean Roger Chiquito Velasquez Actividad 7
# Segundo Nivel A, Programacion Estructurada 2026/11/01
# Tarea 2.3 — Simulación de un problema real mediante matrices
def menu_principal():
    print("\n===== Triki Traba =====")
    print("1. Nueva partida")
    print("2. Ranking de jugadores")
    print("3. Historial de partidas")
    print("4. Instrucciones")
    print("5. Salir")


def option():
    while True:
        op = input("ingrese una opción:").strip()

        if op == "":
            print("Error: opción Vacia")

        elif op.isdigit() == False:
            print("Error: La opción debe ser numerica")

        elif int(op) < 1 or int(op) > 5:
            print("Error: Ingrese solo opcion del 1 al 5.")

        else:
            return int(op)


def tabla():
    tablero = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    return tablero


def modo():
    while True:
        print("\n===== Modo de Juego =====")
        print("1. jugador contra jugador")
        print("2. Jugador contra maquina")
        print("3. regrasar al menu principal")

        select_mode = input("ingrese una opción:").strip()

        if select_mode == "":
            print("Error: opción Vacia")

        elif select_mode.isdigit() == False:
            print("Error: La opción debe ser numerica")

        elif int(select_mode) < 1 or int(select_mode) > 3:
            print("Error: Ingrese solo opcion del 1 al .")

        else:
            return int(select_mode)


def game(tablero, simbolo):
    while True:
        posicion = input("Ingrese una casilla (1-9): ").strip()

        if posicion.isdigit() == False and posicion == "":
            print("Error: Ingrese un número.")

        posicion = int(posicion)

        if posicion < 1 or posicion > 9:
            print("Error: Casilla fuera de rango.")

        fila = (posicion - 1) // 3
        columna = (posicion - 1) % 3

        if tablero[fila][columna] == "X" or tablero[fila][columna] == "O":
            print("Error: Casilla ocupada.")

        tablero[fila][columna] = simbolo
        break


# human and human


def h_a_h():

    print("===== Ingreso de Nombres de Jugadores =====")
    while True:

        player_1 = input("Ingrese nombre del primer jugador: ").strip()
        if player_1.replace(" ", "").isalpha():
            break

        else:
            print("Error: Nombres del primer juagor no validos")
    while True:

        player_2 = input("Ingrese nombre del segundo jugador: ").strip()
        if player_2.replace(" ", "").isalpha():
            break

        else:
            print("Error: Nombre del segundo jugador no valido.")

    return player_1, player_2


def h_a_pc():
    while True:
        player_1 = input("Ingrese nombre del jugador: ").strip()

        if player_1.replace(" ", "").isalpha():
            break
        else:
            print("Error: Nombre no válido.")

    player_2 = "Computadora"

    return player_1, player_2


"""
def tablero_game():
    tablero = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]
    return tablero
"""


def mostrar_tablero(tablero):
    for i in tablero:
        print(i)


def main():
    while True:
        menu_principal()
        op = option()
        if op == 1:
            print("\nNueva partida")
            select_modo = modo()

            if select_modo == 1:
                player_1, player_2 = h_a_h()

                print("\nJugador X:", player_1)
                print("Jugador O:", player_2)

            elif select_modo == 2:
                print("\nJugador contra computadora")
                player_1, player_2 = h_a_pc()

                print("\nJugador X:", player_1)
                print("Jugador O:", player_2)

            if select_modo == 1 or select_modo == 2:
                tablero = tabla()
                mostrar_tablero(tablero)

                game(tablero, "X")
                mostrar_tablero(tablero)

            # modo_juego = modo()
            # modo()

            # for i in range(len(tablero)):
            #   for j in range(len(tablero[i])):
            #      print(tablero[i][j], end=" ")
            # print()

        elif op == 2:
            print("Ranking de jugadores")

        elif op == 3:
            print("Historial de partidas")

        elif op == 4:
            print("Instrucciones")

        elif op == 5:
            print("Gracias por jugar.")
            break


main()
