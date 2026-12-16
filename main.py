import csv

# Lista global con los títulos de las tareas pendientes, en el orden que ve el usuario.
todos = []


def add_one_task(title):
    """Añade una tarea al final de la lista. Rechaza títulos vacíos."""
    title = title.strip()
    if title == "":
        print("Error: el título no puede estar vacío.")
        return
    todos.append(title)


def print_list():
    """Muestra las tareas numeradas empezando en 1."""
    if len(todos) == 0:
        print("No hay tareas pendientes.")
        return
    for position, title in enumerate(todos, start=1):
        print(f"{position}. {title}")


def delete_task(number_to_delete):
    """Elimina la tarea que está en la posición indicada (empezando en 1)."""
    if number_to_delete < 1 or number_to_delete > len(todos):
        print(f"Error: no existe la tarea número {number_to_delete}.")
        return
    todos.pop(number_to_delete - 1)


def save_todos():
    """Guarda las tareas en todos.csv: cabecera 'title' y una tarea por fila."""
    with open("todos.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["title"])
        for title in todos:
            writer.writerow([title])
    print(f"Tareas guardadas en todos.csv: {len(todos)}.")


def load_todos():
    """Reemplaza la lista con las tareas de todos.csv. Si no existe, no cambia nada."""
    try:
        with open("todos.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)  # Salta la primera fila (cabecera) por posición.
            loaded = []
            for row in reader:
                if len(row) == 0:  # Fila vacía: se ignora.
                    continue
                loaded.append(row[0])
    except FileNotFoundError:
        print("No hay todos.csv todavía; la lista no cambia.")
        return
    todos.clear()
    todos.extend(loaded)
    print(f"Tareas cargadas desde todos.csv: {len(todos)}.")


# El menú solo arranca al ejecutar "python3 main.py", no al hacer "import main".
if __name__ == "__main__":
    load_todos()

    while True:
        print()
        print("=== TODO LIST ===")
        print("1. Añadir tarea")
        print("2. Ver tareas")
        print("3. Borrar tarea")
        print("4. Guardar")
        print("5. Cargar")
        print("6. Salir")
        option = input("Elige una opción: ").strip()

        if option == "1":
            title = input("Título de la tarea: ")
            add_one_task(title)
        elif option == "2":
            print_list()
        elif option == "3":
            if len(todos) == 0:
                print("No hay tareas para borrar.")
                continue
            print_list()
            answer = input("Número de la tarea a borrar: ")
            try:
                number = int(answer)
            except ValueError:
                print("Error: escribe un número.")
                continue
            delete_task(number)
        elif option == "4":
            save_todos()
        elif option == "5":
            load_todos()
        elif option == "6":
            save_todos()
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida.")
