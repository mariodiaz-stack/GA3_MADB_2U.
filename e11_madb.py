#                  Ejercicio NO#11
#                      MADB
#       Parte dos de los programas a realizar
# Escribir un programa que pida al usuario un número
# entero y muestre por pantalla un triángulo rectángulo
# como el de más abajo, de altura el número introducido.

numero = int(input("Ingresa un numero entero: "))

asterisco = "*"
for i in range(1, numero + 1):
    print(f"{asterisco}")
    asterisco = asterisco + "*"