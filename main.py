import random

from machine import Pin
from time import sleep


# Pines GPIO donde está conectado cada LED
led_1 = Pin(26, Pin.OUT)
led_2 = Pin(27, Pin.OUT)
led_3 = Pin(14, Pin.OUT)
led_4 = Pin(12, Pin.OUT)

# Pin GPIO donde están conectados los botones de cada led
btn_1 = Pin(17, Pin.IN, Pin.PULL_DOWN)
btn_2 = Pin(16, Pin.IN, Pin.PULL_DOWN)
btn_3 = Pin(4, Pin.IN, Pin.PULL_DOWN)
btn_4 = Pin(2, Pin.IN, Pin.PULL_DOWN)

# Pin GPIO donde está el LED de éxito
led_exito = Pin(5, Pin.OUT)

# Pin GPIO donde está el botón Start
btn_start = Pin(25, Pin.IN, Pin.PULL_DOWN)

# Nombres de los LEDS
leds = {
    "VERDE": led_1,
    "ROJO": led_2,
    "AZUL": led_3,
    "AMARILLO": led_4
}

# LED de cada botón
botones = {
    "VERDE": btn_1,
    "ROJO": btn_2,
    "AZUL": btn_3,
    "AMARILLO": btn_4
}


# Función que contiene la lógica del juego
def iniciar_juego():
    print("\n********** Inicio **********\n")
    longitud_secuencia = input("Longitud de la secuencia [4]: ") # Se pide la longitud de la secuencia
    if longitud_secuencia:
        longitud_secuencia = int(longitud_secuencia) # Se convierte de texto a número
    else:
        longitud_secuencia = 4 # Si el usuario no ingresa la longitud, la longitud será 4

    secuencia_objetivo = [list(leds.keys())[random.randint(1, 4)-1] for i in range(longitud_secuencia)] # Se genera la secuencia
    sleep(1) # Se espera 1 segundo antes de mostrar la secuencia
    for led in secuencia_objetivo: # Se recorre la lista de LEDS de la secuencia generada
        sleep(0.5)
        leds[led].value(1) # Encender LED
        sleep(0.5)
        leds[led].value(0) # Apagar LED

    secuencia_ingresada = [] # Aquí se guardará la secuencia ingresada por el usuario

    while True: # Bucle infinito

        if len(secuencia_ingresada) >= longitud_secuencia: # Si la secuencia ingresada alcanza la longitud, se sale del bucle infinito
            break

        for led, btn in botones.items(): # Por cada botón se hará lo siguiente

            if len(secuencia_ingresada) >= longitud_secuencia: # Si la secuencia ingresada alcanza la longitud, se sale del bucle for
                break

            if btn.value() == True: # Si el botón está presionado
                leds[led].value(1) # Se enciende el LED
                secuencia_ingresada.append(led) # Se agrega el nombre del LED a la secuencia del usuario

                while True: # Bucle infinito para mirar si el botón se dejó presionado
                    sleep(0.1)
                    if btn.value() == False: # Si el botón se dejó de presionar, apaga el LED y sale del bucle infinito
                        leds[led].value(0)
                        break
                sleep(0.1)
            else:
                leds[led].value(0) # Si el botón no fue presionado, se asegura de apagar el LED

    resultado = True
    for i in range(longitud_secuencia):
        if secuencia_objetivo[i] != secuencia_ingresada[i]: # Compara la secuencia objetivo con la secuencia ingresada por el usuario
            resultado = False # Si hay algo diferente, es porque la secuencia del usuario es incorrecta

    # Mostrar resultado y las secuencias
    if resultado:
        print("\nSecuencia objetivo: ", ", ".join(secuencia_objetivo))
        print("Secuencia ingresada: ", ", ".join(secuencia_ingresada))
        print("\nGanaste")
        led_exito.value(1)
    else:
        print("\nSecuencia objetivo: ", ", ".join(secuencia_objetivo))
        print("Secuencia ingresada: ", ", ".join(secuencia_ingresada))
        print("\nHas perdido, pulsa el botón Start para un nuevo intento")


while True:
    if btn_start.value() == True: # Cuando se presione el botón de iniciar, se hace lo siguiente:
        led_exito.value(0) # Se asegura que el LED de éxito esté apagado
        iniciar_juego() # Ejecuta la función que contiene la lógica del juego
