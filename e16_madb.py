#                  Ejercicio NO#16
#                      MADB
#       Parte dos de los programas a realizar
# Escribir un programa que pida al usuario una palabra
# y luego muestre por pantalla una a una las letras de la
# palabra introducida empezando por la última.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
print(titulo)

palabra_usuario = input("Ingresa una palabra: ").strip()

for caracter in palabra_usuario[::-1]:
    print(f"{caracter}")