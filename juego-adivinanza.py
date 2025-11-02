
import random

from sympy import false, true
numero_secreto = random.randint(1,100)
cantidad_intentos = 0
cantidad_maxima_intentos = 5
adivinado = false

print("¡Bienvenido al juego de adivinar el número secreto!")

while not adivinado and cantidad_intentos < cantidad_maxima_intentos:
    numero = int(input("Introduce un número del 1 al 99: "))

    if numero == numero_secreto:
        print("¡Felicidades haz adivinado el número secreto!")
        adivinado = true
    elif numero < numero_secreto:
        print("El número es mayor al ingresado")
    else:
        print("El número es menor al ingresado")
    cantidad_intentos += 1

if not cantidad_intentos < cantidad_maxima_intentos:
    print("¡Game over! No haz podido adivinar dentro de los 5 intentos")