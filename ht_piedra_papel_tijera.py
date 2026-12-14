
# ==================================================
# PROYECTO INTEGRADOR - LÓGICA DE PROGRAMACIÓN
# Juego: Piedra, Papel o Tijera
# Autor: Henry David Tulcanazo Guerrero
# ==================================================

# Importar la biblioteca para generar números aleatorios.
import random

# Almacenar las opciones fijas del juego mediante una tupla.
opciones = ("Piedra", "Papel", "Tijera")

# Crear una lista vacía para registrar los resultados de las rondas.
historial = []

# Inicializar el marcador mediante un diccionario.
marcador = {"Jugador": 0, "Computadora": 0, "Empates": 0}



# ==================================================
# DEFINICIÓN DE FUNCIONES
# ==================================================

# Definir una función sin retorno para mostrar el menú.
def mostrar_menu():
    # Mostrar las opciones disponibles para el jugador.
    print("\n1. Piedra")
    # Mostrar la segunda opción del juego.
    print("2. Papel")
    # Mostrar la tercera opción del juego.
    print("3. Tijera")


# Definir una función con retorno para solicitar la jugada.
def solicitar_jugada():
    # Solicitar al jugador que seleccione una opción.
    jugada = input("Seleccione una opción (1, 2 o 3): ")

    # Repetir la solicitud mientras la opción sea incorrecta.
    while jugada != "1" and jugada != "2" and jugada != "3":
        # Informar al jugador que la opción ingresada no es válida.
        print("Opción incorrecta. Ingrese únicamente 1, 2 o 3.")

        # Solicitar nuevamente una opción.
        jugada = input("Seleccione una opción (1, 2 o 3): ")

    # Convertir la opción válida en un número entero.
    jugada = int(jugada)

    # Retornar la jugada seleccionada por el usuario.
    return jugada


# Definir una función con retorno para generar la jugada aleatoria.
def generar_jugada():
    # Generar un número aleatorio entre 1 y 3.
    computadora = random.randint(1, 3)

    # Retornar la jugada generada para la computadora.
    return computadora



# Definir una función con parámetros para determinar el resultado.
def determinar_resultado(jugada, computadora):

    # Comprobar si ambos participantes eligieron la misma opción.
    if jugada == computadora:
        # Retornar el resultado de empate.
        return "Empate"

    # Comprobar si el jugador seleccionó piedra y la computadora tijera.
    elif jugada == 1 and computadora == 3:
        # Retornar el resultado de victoria.
        return "Victoria"

    # Comprobar si el jugador seleccionó papel y la computadora piedra.
    elif jugada == 2 and computadora == 1:
        # Retornar el resultado de victoria.
        return "Victoria"

    # Comprobar si el jugador seleccionó tijera y la computadora papel.
    elif jugada == 3 and computadora == 2:
        # Retornar el resultado de victoria.
        return "Victoria"

    # Considerar las combinaciones restantes como derrotas.
    else:
        # Retornar el resultado de derrota.
        return "Derrota"



# Definir una función para actualizar el marcador y el historial.
def registrar_resultado(resultado, marcador, historial):

    # Comprobar si el jugador ganó la ronda.
    if resultado == "Victoria":
        # Incrementar la puntuación del jugador.
        marcador["Jugador"] = marcador["Jugador"] + 1

    # Comprobar si la computadora ganó la ronda.
    elif resultado == "Derrota":
        # Incrementar la puntuación de la computadora.
        marcador["Computadora"] = marcador["Computadora"] + 1

    # Considerar el resultado restante como empate.
    else:
        # Incrementar el contador de empates.
        marcador["Empates"] = marcador["Empates"] + 1

    # Agregar el resultado de la ronda a la lista del historial.
    historial.append(resultado)


# Definir una función sin retorno para mostrar el marcador.
def mostrar_marcador(marcador):

    # Mostrar el encabezado del marcador acumulado.
    print("\n--- MARCADOR ACUMULADO ---")

    # Mostrar la cantidad de victorias del jugador.
    print("Jugador:", marcador["Jugador"])

    # Mostrar la cantidad de victorias de la computadora.
    print("Computadora:", marcador["Computadora"])

    # Mostrar la cantidad de empates registrados.
    print("Empates:", marcador["Empates"])



# Definir una función con retorno para consultar si desea continuar.
def preguntar_continuar():

    # Preguntar al jugador si desea jugar otra ronda.
    continuar = input("\n¿Desea continuar jugando? (si/no): ")

    # Repetir la pregunta mientras la respuesta no sea válida.
    while continuar != "si" and continuar != "no":
        # Informar que la respuesta ingresada es incorrecta.
        print("Respuesta incorrecta. Ingrese únicamente si o no.")

        # Solicitar nuevamente una respuesta válida.
        continuar = input("¿Desea continuar jugando? (si/no): ")

    # Retornar la respuesta válida del jugador.
    return continuar


# Definir una función para mostrar los resultados finales.
def mostrar_resultados_finales(marcador, historial):

    # Mostrar el encabezado de los resultados finales.
    print("\n========== RESULTADOS FINALES ==========")

    # Mostrar la cantidad total de rondas jugadas.
    print("Total de rondas:", len(historial))

    # Mostrar las victorias obtenidas por el jugador.
    print("Victorias del jugador:", marcador["Jugador"])

    # Mostrar las derrotas obtenidas por el jugador.
    print("Derrotas del jugador:", marcador["Computadora"])

    # Mostrar la cantidad de empates.
    print("Empates:", marcador["Empates"])

    # Mostrar el historial de resultados en orden.
    print("Historial de rondas:", historial)

    # Comprobar si el jugador obtuvo más victorias.
    if marcador["Jugador"] > marcador["Computadora"]:
        # Informar que el jugador ganó la partida.
        print("¡Felicitaciones! Ganaste la partida.")

    # Comprobar si la computadora obtuvo más victorias.
    elif marcador["Computadora"] > marcador["Jugador"]:
        # Informar que la computadora ganó la partida.
        print("La computadora ganó la partida.")

    # Considerar la igualdad de puntuaciones como empate.
    else:
        # Informar que la partida terminó en empate.
        print("La partida terminó en empate.")

    # Mostrar el mensaje de despedida.
    print("¡Gracias por jugar!")



# ==================================================
# PROGRAMA PRINCIPAL
# ==================================================

# Mostrar el mensaje de bienvenida al jugador.
print("========================================")
# Mostrar el nombre del juego.
print("BIENVENIDO A PIEDRA, PAPEL O TIJERA")
# Mostrar el separador de la presentación.
print("========================================")

# Inicializar la variable que controla la repetición del juego.
continuar = "si"

# Repetir las rondas mientras el jugador desee continuar.
while continuar == "si":

    # Llamar a la función que muestra las opciones del juego.
    mostrar_menu()

    # Obtener la opción seleccionada por el jugador.
    jugada = solicitar_jugada()

    # Obtener la opción aleatoria de la computadora.
    computadora = generar_jugada()

    # Mostrar la elección del jugador utilizando la tupla.
    print("\nEl jugador eligió:", opciones[jugada - 1])

    # Mostrar la elección de la computadora utilizando la tupla.
    print("La computadora eligió:", opciones[computadora - 1])

    # Determinar el resultado de la ronda mediante la función.
    resultado = determinar_resultado(jugada, computadora)

    # Mostrar el resultado obtenido en la ronda.
    print("Resultado de la ronda:", resultado)

    # Actualizar el diccionario del marcador y la lista del historial.
    registrar_resultado(resultado, marcador, historial)

    # Mostrar el marcador acumulado de la partida.
    mostrar_marcador(marcador)

    # Consultar si el jugador desea continuar jugando.
    continuar = preguntar_continuar()

# Mostrar los resultados finales cuando termine el ciclo.
mostrar_resultados_finales(marcador, historial)
