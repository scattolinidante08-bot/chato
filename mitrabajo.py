import random
"""
Muy bien como primera versión de función, muy bien las validaciones.
Mi recomendación es que 
separen la lógica del juego en funciones más pequeñas. 
Recuerden que una función debe tener un único propósito. Podrían hacer una función sólo para mostrar el menú, y otra para evaluar las adivinanzas, mostrar el historial y otrajugar
Falta llamar a la función adivina_el_numero_con_menu() y ejecutarla. 
"""


def adivina_el_numero_con_menu():
    """
    Juego de adivinanza de números con un menú interactivo y un registro de historial.
    """
    numero_secreto = random.randint(1, 100)
    intentos = 0
    historial_intentos = []
    adivinado = False

    print("🎲 ¡Bienvenido al juego de adivina el número!")
    print("Estoy pensando en un número entre 1 y 100.")

    while not adivinado:
        print("\n--- Menú ---")
        print("1. Adivinar un número")
        print("2. Ver mi historial de intentos")
        print("3. Salir del juego")

        opcion = input("Elige una opción (1, 2 o 3): ")

        if opcion == '1':
            try:
                adivinanza = int(input("Ingresa tu adivinanza: "))
                intentos += 1
                historial_intentos.append(adivinanza)

                if adivinanza < numero_secreto:
                    print("El número es más alto. ¡Inténtalo de nuevo!")
                elif adivinanza > numero_secreto:
                    print("El número es más bajo. ¡Inténtalo de nuevo!")
                else:
                    print(
                        f"¡Correcto! Adivinaste el número en {intentos} intentos.")
                    adivinado = True

            except ValueError:
                print("Entrada inválida. Por favor, ingresa un número.")

        elif opcion == '2':
            if not historial_intentos:
                print("Todavía no has hecho ningún intento.")
            else:
                print("--- Tu Historial de Intentos ---")
                for i, intento in enumerate(historial_intentos, 1):
                    print(f"Intento {i}: {intento}")

        elif opcion == '3':
            print("¡Gracias por jugar! El número secreto era:", numero_secreto)
            break
        else:
            print("Opción no válida. Por favor, elige 1, 2 o 3.")