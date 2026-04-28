#                  Ejercicio NO#2
#                      MADB
#          Lista de Tareas (bucle for)

print(" Reguistro de tareas ")
cantidad = int(input(" ¿Cuantas tareas deseas ingresar?: "))
tareas = []
for i in range(cantidad):
    tarea = input(f" Ingrese la tarea #{i + 1}: ")
    tareas.append(tarea)
print(" Tarea reguistradas: ")
for i in range(len(tareas)):
    print(f" Tarea {i + 1}: {tareas[i]}")