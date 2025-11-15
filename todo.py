#To-do app 

def leer_tareas():
    try:
        with open("tareas.txt", "r") as archivo:
            tareas = [linea.strip() for linea in archivo.readlines()]
    except FileNotFoundError:
        tareas = []
    
    return tareas

def guardar_tareas(tareas):
    with open("tareas.txt", "w") as archivo:
        for tarea in tareas:
            archivo.write(tarea + "\n")


def mostrar_menu():
    print("\n --- Gestor de tareas ---")
    print("1) Ver tareas")
    print("2) Agregar tarea")
    print("3) Completar tarea")
    print("4) Salir")

def ver_tareas(tareas):
    if not tareas:
        print("No hay tareas pendientes.")
    else:
        print("\n Tareas pendientes:")
        for i, tarea in enumerate(tareas, start=1):
            print(f"{i}. {tarea}")

def agregar_tareas(tareas):
    tarea = input("Escribe la tarea: ")
    tareas.append(tarea)
    print(f"Tarea '{tarea}' agregada.")

def completar_tareas(tareas):
    ver_tareas(tareas)
    if tareas:
        try:
            num = int(input("Numero de tarea completada: "))
            if 1 <= num <= len(tareas):
                tarea = tareas.pop(num - 1)
                print(f"Tarea '´{tarea}' completada.")
            else:
                print("Numero no valido.")
        except ValueError:
            print("Ingresa un numero valido.")

def main():
    tareas = leer_tareas()

    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            ver_tareas(tareas)
        elif opcion == "2":
            agregar_tareas(tareas)
        elif opcion == "3":
            completar_tareas(tareas)
        elif opcion == "4":
            guardar_tareas(tareas)
            print("Hasta luego!")
            break
        else:
            print("Opcion invalida.")

if __name__ == "__main__":
    main()