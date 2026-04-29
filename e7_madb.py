#                  Ejercicio NO#7
#                      MADB
#       Parte dos de los programas a realizar
# Escribir un programa que pregunte al usuario su edad
# y muestre por pantalla todos los años que ha cumplido
# (desde 1 hasta su edad).

edad = int(input("Introduce tu edad: "))
print("Todos tus años cumplidos: ")

for i in range(1, edad + 1):
    print("Has cumplido " + str(i) + " años")