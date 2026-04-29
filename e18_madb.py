#                  Ejercicio NO#18
#                      MADB
#       Parte dos de los programas a realizar
# Escribir un programa que muestre el eco de
# todo lo que el usuario introduzca hasta que el
#  usuario escriba salir que terminará.

from colorama import init, Fore, Back, Style


import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.RED + "Texto en color rojo")

while True:
    entrada = input("Dime algo (escribe 'salir' para terminar): ")
    if entrada.lower() == "salir":
        break
    print(entrada)