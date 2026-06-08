"""
Nombre: Yismel Duverge
Equipo: 2
Dispositivo: LED
Rol: Salida
Descripción: Encender y apagar un LED conectado al GPIO17 de la
Raspberry Pi utilizando la librería gpiozero.
"""

import time
from gpiozero import LED

# GPIO donde está conectado el LED
LED_PIN = 17


def setup():
    """
    Inicializa el LED.
    """
    print("[INFO] Inicializando LED...")

    led = LED(LED_PIN)

    print(f"[INFO] LED configurado en GPIO {LED_PIN}")

    return led


def loop(led):
    """
    Bucle principal de encendido y apagado.
    """
    print("[INFO] Ejecutando prueba. Presiona Ctrl+C para salir.")

    try:
        while True:

            # Encender LED
            print("[INFO] LED ENCENDIDO")
            led.on()
            time.sleep(3)

            # Apagar LED
            print("[INFO] LED APAGADO")
            led.off()
            time.sleep(3)

    except KeyboardInterrupt:
        print("\n[INFO] Prueba interrumpida por el usuario.")
        led.off()


if __name__ == "__main__":

    dispositivo = setup()

    loop(dispositivo)
