# PROYECTO RASPBERRY PI

Repositorio para la practica 2 del Seminario de Microcompuadoras para Prototipos

## 4.1 Investigación individual

### Métodos de acceso al hardware en Raspberry Pi con Ubuntu

En Raspberry Pi con Ubuntu, el acceso al hardware puede realizarse usando librerías modernas como `lgpio`, `gpiozero`, `rpi-lgpio`, `rpi_ws281x`, `opencv-python`, `picamera2`, `evdev` y `pygame`. Es importante considerar que algunas librerías clásicas como `RPi.GPIO` pueden presentar limitaciones o problemas de compatibilidad en versiones recientes de Raspberry Pi y Ubuntu.

### 1. GPIO, I2C, SPI y PWM

Para trabajar con GPIO en Ubuntu se recomienda usar `lgpio` o `gpiozero`, ya que permiten controlar pines digitales desde Python. GPIO se utiliza para leer entradas digitales, como botones o sensores, y controlar salidas, como LEDs o relés.

Instalación sugerida:

```bash
sudo apt update
sudo apt install python3-lgpio python3-gpiozero -y
```

Para I2C y SPI, primero se deben habilitar las interfaces correspondientes y luego utilizar librerías compatibles desde Python. Estas interfaces permiten comunicación con sensores, pantallas, módulos ADC, controladores de motores y otros periféricos.

Para PWM, se puede utilizar `gpiozero.PWMLED` para variar la intensidad de un LED o generar señales de control simples. En proyectos más complejos, PWM también se utiliza para controlar servos y motores.

### 2. Motores Stepper

Los motores paso a paso pueden controlarse enviando una secuencia ordenada de señales digitales a un driver, como ULN2003, A4988 o DRV8825. En Python se pueden usar librerías como `gpiozero`, `lgpio` o librerías de Adafruit dependiendo del controlador utilizado.

Instalación sugerida:

```bash
sudo apt install python3-gpiozero python3-lgpio -y
pip install adafruit-circuitpython-motorkit
```

El control básico consiste en activar bobinas o enviar señales STEP/DIR al driver para definir dirección y cantidad de pasos.

### 3. Cámara desde Python

Para acceder a una cámara desde Python se puede utilizar `opencv-python` con `cv2.VideoCapture()`, especialmente si se trabaja con cámaras USB. En Raspberry Pi OS también se puede usar `picamera2`, aunque en Ubuntu puede requerir configuración adicional.

Instalación sugerida:

```bash
pip install opencv-python
```

Ejemplo de uso general:

```python
import cv2

cam = cv2.VideoCapture(0)
ret, frame = cam.read()

if ret:
    cv2.imwrite("captura.jpg", frame)

cam.release()
```

### 4. LEDs direccionables con rpi_ws281x

La librería `rpi_ws281x` permite controlar LEDs direccionables tipo WS2812 o NeoPixel. Estos LEDs se controlan mediante un solo pin de datos y permiten modificar el color de cada LED individualmente. La librería utiliza PWM, PCM o SPI para generar la señal necesaria.

Instalación sugerida:

```bash
sudo pip install rpi_ws281x
```

También puede utilizarse:

```bash
pip install adafruit-circuitpython-neopixel
```

Estos LEDs suelen requerir cuidado especial con la alimentación, ya que tiras largas pueden consumir bastante corriente. También se recomienda verificar el nivel lógico de la señal de datos.

### 5. Joystick Logitech F710 desde Python

El joystick Logitech F710 puede accederse desde Linux como un dispositivo de entrada. En Python se puede leer usando `evdev` o `pygame`. La librería `evdev` permite leer eventos directamente desde `/dev/input/eventX`, mientras que `pygame` ofrece una interfaz más sencilla para detectar botones, ejes y movimientos del joystick.

Instalación sugerida:

```bash
pip install evdev pygame
```

Para verificar si el joystick fue detectado:

```bash
ls /dev/input/
```

o:

```bash
cat /proc/bus/input/devices
```

### 6. Conclusión de la investigación

Para esta práctica se decidió iniciar con una prueba básica de LED utilizando GPIO, ya que permite comprobar el funcionamiento de los pines de salida de la Raspberry Pi de forma sencilla. En el caso del Equipo 2, más adelante se puede extender el trabajo hacia sensores ultrasónicos y LEDs RGB direccionables, utilizando librerías como `gpiozero`, `lgpio` y `rpi_ws281x`.

