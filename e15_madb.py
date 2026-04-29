#                  Ejercicio NO#15
#                      MADB
#       Parte dos de los programas a realizar
# Escribir un programa que pida al usuario un número entero
# y muestre por pantalla si es un número primo o no.

import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
print(titulo)

n = int(input("Introduce un número: "))
primo = n > 1
for i in range(2, n):
    if n % i == 0:
        primo = False
        break
print("Es primo" if primo else "No es primo")