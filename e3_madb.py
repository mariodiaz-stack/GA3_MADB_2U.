#                  Ejercicio NO#3
#                      MADB
#      Simulación de errores en logs (bucle for)

print(" Simulador de logs de error ")
errores = int(input("¿Cuantos errores de sea simular? "))

for i in range(1, errores + 1):
    print(f" [Error {i}] Fallo detectado en el sistema de base de datos.")