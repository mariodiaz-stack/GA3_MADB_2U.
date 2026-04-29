#                  Ejercicio NO#14
#                      MADB
#       Parte dos de los programas a realizar
# Escribir un programa que almacene la cadena de caracteres
# contraseña en una variable, pregunte al usuario por la
# contraseña hasta que introduzca la contraseña correcta.

import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
print(titulo)
password_correcta = "200719"
password_usuario = ""

while password_usuario != password_correcta:
    password_usuario = input("Introduce la contraseña: ")

    if password_usuario != password_correcta:
        print(" Contraseña incorrecta. Inténtalo de nuevo.")
print("¡Acceso concedido!")
print(" Bienvenido otra vez en que lo puedo ayudar ")