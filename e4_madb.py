#                  Ejercicio NO#4
#                      MADB
# Simulación de carga de servidores (bucles anidados)

print(" Crga de servidores (antidad) ")
servidores = int(input("¿Cuantos servidores deas simular?:"))
procesos = int(input("¿Cuantos procesos por servidor?:"))

for i in range(1, servidores + 1):
    print(f" Servidores #{i}: ")
    for j in range(1, procesos + 1):
        print(f" Cargando proceso {j}:")