estudiantes = []

def agregar():
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    promedio = float(input("Promedio: "))
    estudiantes.append({"nombre": nombre, "edad": edad, "promedio": promedio})
    print("Estudiante agregado.\n")

def mostrar():
    if not estudiantes:
        print("No hay estudiantes.\n")
        return
    for e in estudiantes:
        print(e)
    print()

def mejor():
    if not estudiantes:
        print("No hay estudiantes.\n")
        return
    m = max(estudiantes, key=lambda x: x["promedio"])
    print("Mejor promedio:", m, "\n")

def buscar():
    nombre = input("Nombre a buscar: ").lower()
    for e in estudiantes:
        if e["nombre"].lower() == nombre:
            print("Encontrado:", e, "\n")
            return
    print("No encontrado.\n")

def eliminar():
    nombre = input("Nombre a eliminar: ").lower()
    for e in estudiantes:
        if e["nombre"].lower() == nombre:
            estudiantes.remove(e)
            print("Eliminado.\n")
            return
    print("No encontrado.\n")

while True:
    print("1. Agregar")
    print("2. Mostrar")
    print("3. Mejor promedio")
    print("4. Buscar")
    print("5. Eliminar")
    print("6. Salir")

    op = input("Opción: ")

    if op == "1": agregar()
    elif op == "2": mostrar()
    elif op == "3": mejor()
    elif op == "4": buscar()
    elif op == "5": eliminar()
    elif op == "6":
        print("Adiós.")
        break
    else:
        print("Opción inválida.\n")