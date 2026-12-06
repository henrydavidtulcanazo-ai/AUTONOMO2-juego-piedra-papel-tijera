# Importar la biblioteca para generar números aleatorios.
import random

# Mostrar el mensaje de bienvenida al jugador.
print("Bienvenido al juego Piedra, Papel o Tijera")

# Inicializar el marcador del jugador en cero.
puntos_jugador = 0

# Inicializar el marcador de la computadora en cero.
puntos_computadora = 0
# Inicializar la opción que permite comenzar la primera ronda.
continuar = "si"

# Repetir las rondas mientras el jugador desee continuar.
while continuar == "si":
    # Mostrar la opción número 1 al jugador.
    print("1. Piedra")
    
    # Mostrar la opción número 2 al jugador.
    print("2. Papel")
    
    # Mostrar la opción número 3 al jugador.
    print("3. Tijera")
    
    # Solicitar y almacenar la jugada ingresada.
    jugada = input("Selecciona una opción (escribe 1,2 o 3): ")
    # Repetir la solicitud mientras la jugada sea inválida.
    while jugada != "1" and jugada != "2" and jugada != "3":
    
        # Informar al jugador que la opción ingresada es incorrecta.
        print("Opción inválida. Debe ingresar únicamante 1, 2 o 3.")
    
        # Mostrar nuevamente la opción piedra.
        print("1. Piedra")
    
        # Mostrar nuevamente la opción papel.
        print("2. Papel")
    
        # Mostrar nuevamente la opción tijera.
        print("3. Tijera")
    
        # Solicitar y almacenar una nueva jugada.
        jugada = input("Selecciona una opción (escribe 1, 2 o 3): ")
        
    # Convertir la jugada validada de texto a número entero.
    jugada = int(jugada)
    
    # Generar una jugada aleatoria para la computadora.
    computadora = random.randint(1, 3)
    
    # Comprobar si ambas jugadas son iguales.
    if jugada == computadora:
    
        # Mostrar el resultado cuando existe un empate.
        print("Empate")
    
    # Evaluar las jugadas cuando no existe un empate.
    else:
    
        # Comprobar las tres combinaciones ganadoras del jugador.
        if (jugada == 1 and computadora == 3) or (jugada == 2 and computadora == 1) or (jugada == 3 and computadora == 2):
    
            # Incrementar en uno los puntos del jugador.
            puntos_jugador = puntos_jugador + 1
    
            # Informar al jugador que ganó la ronda.
            print("¡Ganaste!")
    
        # Ejecutar estas instrucciones si el jugador no gana.
        else:
    
            # Incrementar en uno los puntos de la computadora.
            puntos_computadora = puntos_computadora + 1
    
            # Informar al jugador que perdió la ronda.
            print("¡Perdiste!")    
            
    # Mostrar el encabezado del marcador acumulado.
    print("Marcador acumulado")
    
    # Mostrar la cantidad de puntos obtenidos por el jugador.
    print("Jugador:", puntos_jugador)
    
    # Mostrar la cantidad de puntos obtenidos por la computadora.
    print("Computadora:", puntos_computadora)

    # Preguntar al jugador si desea jugar otra ronda.
    continuar = input("¿Deseas jugar nuevamente? (si/no): ")

    # Validar que la respuesta sea si o no.
    while continuar != "si" and continuar != "no":

        # Informar que la respuesta ingresada es incorrecta.
        print("Opción inválida. Ingresa si o no.")

        # Solicitar nuevamente una respuesta válida.
        continuar = input("¿Deseas jugar nuevamente? (si/no): ")  

# Mostrar el encabezado del marcador final.
print("Marcador final")

# Mostrar los puntos totales obtenidos por el jugador.
print("Jugador:", puntos_jugador)

# Mostrar los puntos totales obtenidos por la computadora.
print("Computadora:", puntos_computadora)

# Mostrar el mensaje de despedida al jugador.
print("¡Muchas gracias por jugar!")        


        