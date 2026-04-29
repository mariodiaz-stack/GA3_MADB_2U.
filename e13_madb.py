#                  Ejercicio NO#13
#                      MADB
#       Parte dos de los programas a realizar
# Escribir un programa que pida al usuario un número entero
# y muestre por pantalla un triángulo rectángulo como el de
# más abajo.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
print(titulo)

n = int(input("Ingresa la altura del triángulo (número de filas): "))
for i in range(1, (n * 2), 2):
    for j in range(i, 0, -2):
        print(j, end=" ")
    print("")
