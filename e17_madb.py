#                  Ejercicio NO#17
#                      MADB
#       Parte dos de los programas a realizar
# Escribir un programa en el que se pregunte al usuario por
# una frase y una letra, y muestre por pantalla el número de
# veces que aparece la letra en la frase.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
print(titulo)

frase = input("Introduce una frase: ")
letra = input("Introduce una letra: ")
print(f"La letra '{letra}' aparece {frase.count(letra)} veces.")
