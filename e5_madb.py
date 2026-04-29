#                  Ejercicio NO#5
#                      MADB
# Visualización de puestos por departamento (bucles anidados)

print(" Puestos ppor departamento ")
departamentos = int(input("¿Cuantos departamentpos hay?:"))
nombres_departamentos = []
for i in range(departamentos):
    nombre = input(f"Nombre del departamento #{i + 1}:")
    nombres_departamentos.append(nombre)
    puestos = int(input(f"¿Cuantos puestos tiene{nombre}?:"))
    print(f"Puestos en {nombre}:")