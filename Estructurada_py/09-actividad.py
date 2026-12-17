# Jean Roger Chiquito Velasquez Actividad 7
# Segundo Nivel A, Programacion Estructurada 2026/10/29
# Tarea 2.3 — Simulación de un problema real mediante matrices


import random
import time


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
            print("Error: Ingrese solo opcion del 1 al 3")

        else:
            return int(select_mode)


def game(tablero, simbolo):
    inicio = time.time()

    while True:
        posicion = input("Ingrese una casilla (1-9): ").strip()

        if time.time() - inicio > 10:
            print("Tiempo agotado. Pierde su turno.")
            return

        if posicion.isdigit() == False or posicion == "":
            print("Error: Ingrese un número.")
            continue

        posicion = int(posicion)

        if posicion < 1 or posicion > 9:
            print("Error: Casilla fuera de rango.")
            continue

        fila = (posicion - 1) // 3
        columna = (posicion - 1) % 3

        if tablero[fila][columna] == "X" or tablero[fila][columna] == "O":
            print("Error: Casilla ocupada.")
            continue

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


def game_pc(tablero):
    libres = []

    for i in range(3):
        for j in range(3):
            if tablero[i][j] != "X" and tablero[i][j] != "O":
                libres.append([i, j])

    fila, columna = random.choice(libres)

    tablero[fila][columna] = "O"


def turnos(tablero, player_1, player_2, select_modo, ranking, historial):
    simbolo = "X"
    inicio = time.time()
    winner = ""

    while True:
        if simbolo == "X":
            print("\nTurno de:", player_1)
            game(tablero, simbolo)

        else:
            print("\nTurno de:", player_2)

            if select_modo == 2:
                game_pc(tablero)

            else:
                game(tablero, simbolo)

        mostrar_tablero(tablero)

        if ganador(tablero, simbolo):

            if simbolo == "X":
                winner = player_1

            else:
                winner = player_2
            print("\n¡Felicidades! El ganador es:", winner)
            break

        if empate(tablero):
            print("\nLa partida terminó en empate.")
            break

        if simbolo == "X":
            simbolo = "O"

        else:
            simbolo = "X"

    fin = time.time()
    duracion = fin - inicio

    print(f"Duración de la partida: {duracion:.2f} segundos")

    if select_modo == 1:
        modalidad = "Jugador contra jugador"

    else:
        modalidad = "Jugador contra computadora"

    if winner != "":
        ranking.append([winner, duracion, modalidad])
        resultado = winner

    else:
        resultado = "Empate"

    historial.append([player_1, player_2, resultado, duracion])


def empate(tablero):
    for i in range(3):
        for j in range(3):

            if tablero[i][j] != "X" and tablero[i][j] != "O":
                return False

    return True


def ganador(tablero, simbolo):

    for i in range(3):

        # Verificar filas
        if tablero[i][0] == simbolo and tablero[i][1] == simbolo and tablero[i][2] == simbolo:
            return True

        # Verificar columnas
        if tablero[0][i] == simbolo and tablero[1][i] == simbolo and tablero[2][i] == simbolo:
            return True

    # Verificar diagonal principal
    if tablero[0][0] == simbolo and tablero[1][1] == simbolo and tablero[2][2] == simbolo:
        return True

    # Verificar diagonal secundaria
    if tablero[0][2] == simbolo and tablero[1][1] == simbolo and tablero[2][0] == simbolo:
        return True

    return False


def mostrar_tablero(tablero):
    for i in tablero:
        print(i)


def mostrar_ranking(ranking):
    print("\n===== Ranking de jugadores =====")

    if len(ranking) == 0:
        print("No hay resultados registrados.")
        return

    ranking.sort(key=lambda i: i[1])

    for i in range(len(ranking)):
        print(
            f"{i + 1}. {ranking[i][0]} - {ranking[i][1]:.2f} s - {ranking[i][2]}")


def mostrar_historial(historial):
    print("\n===== Historial de partidas =====")

    if len(historial) == 0:
        print("No hay partidas registradas.")
        return

    for i in range(len(historial)):
        print(f"\nPartida {i + 1}")
        print("Jugador X:", historial[i][0])
        print("Jugador O:", historial[i][1])
        print("Resultado:", historial[i][2])
        print(f"Duración: {historial[i][3]:.2f} segundos")


def instrucciones():
    print("\n===== INSTRUCCIONES DEL JUEGO =====")
    print("1. Seleccione una modalidad de juego.")
    print("2. El primer jugador utiliza X.")
    print("3. El segundo jugador o computadora utiliza O.")
    print("4. Seleccione una casilla libre del 1 al 9.")
    print("5. Cada jugador tiene 10 segundos por turno.")
    print("6. Si supera los 10 segundos, pierde su turno.")
    print("7. Las entradas incorrectas no reinician el tiempo.")
    print("8. Gana quien consiga tres símbolos iguales en línea.")
    print("9. Si se llena el tablero sin ganador, hay empate.")
    print("10. Las victorias se registran en el ranking.")
    print("11. Todas las partidas se registran en el historial.")


def main():
    ranking = []
    historial = []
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

                turnos(tablero, player_1, player_2,
                       select_modo, ranking, historial)

            # modo_juego = modo()
            # modo()

            # for i in range(len(tablero)):
            #   for j in range(len(tablero[i])):
            #      print(tablero[i][j], end=" ")
            # print()

        elif op == 2:
            mostrar_ranking(ranking)

        elif op == 3:
            mostrar_historial(historial)

        elif op == 4:
            instrucciones()

        elif op == 5:
            print("Gracias por jugar.")
            break


main()
