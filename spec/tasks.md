# Tareas: Todo List CLI

Checklist sacada de [plan.md](plan.md). Marca cada casilla al verificarla.

Prueba suelta: `python3 -m unittest -v test.TodoListTests.<prueba>`

## Preparación

- [ ] Borrar `print("Hello World")` de `main.py`.
  Verificar: `python3 main.py` no imprime nada. · Plan: paso 1
- [ ] Añadir `import csv` al principio de `main.py`.
  Verificar: `python3 main.py` no da error. · Plan: paso 1
- [ ] Crear la lista global vacía `todos`.
  Verificar: `python3 -c "import main; print(main.todos)"` imprime `[]`. · Plan: paso 2

## Funciones

- [ ] `add_one_task`: añadir el título al final con `append`.
  Verificar: `test_add_one_task_adds_title`, `test_add_many_tasks_keeps_order`. · Plan: paso 3
- [ ] `add_one_task`: rechazar título vacío o solo espacios (`strip`) con mensaje de error.
  Verificar: manual, `add_one_task('   ')` da error y `todos` sigue `[]`. · Plan: paso 4
- [ ] `print_list`: mostrar `1. título`, `2. título`… o `No hay tareas pendientes.`
  Verificar: `test_print_list_shows_numbered_tasks` + manual con lista vacía. · Plan: paso 5
- [ ] `delete_task`: borrar con `pop` la posición indicada (restando 1).
  Verificar: `test_delete_task_removes_correct_one`, `test_delete_first_and_last`. · Plan: paso 6
- [ ] `delete_task`: si la posición no existe, error y lista sin cambios.
  Verificar: `test_delete_invalid_number_does_not_crash` + manual con `0`, `-1` y uno mayor que el total. · Plan: paso 7

## Persistencia (CSV)

- [ ] Añadir `todos.csv` a `.gitignore`.
  Verificar: tras guardar, `git status` no muestra `todos.csv`. · Plan: paso 8
- [ ] `save_todos`: escribir cabecera `title` y una fila por tarea con `csv.writer`, e imprimir cuántas.
  Verificar: `test_save_creates_csv_file` + abrir `todos.csv` y ver comillas en un título con coma. · Plan: paso 9
- [ ] `load_todos`: si no existe `todos.csv`, avisar con `try/except FileNotFoundError` sin tocar `todos`.
  Verificar: `test_load_without_file_does_not_crash`. · Plan: paso 10
- [ ] `load_todos`: saltar la primera fila y las vacías, reemplazar `todos` con `clear` + `extend`, imprimir cuántas.
  Verificar: `test_save_and_load_round_trip`, `test_load_replaces_current_list` + manual con una tarea llamada `title`. · Plan: paso 11

## Menú CLI

- [ ] Crear bucle del menú dentro de `if __name__ == "__main__":` con salir (`6`) y `Opción no válida.`
  Verificar: todas las pruebas que ya pasaban siguen pasando + manual `9` y luego `6`. · Plan: paso 12
- [ ] Opción 1: pedir título con `input()` y llamar a `add_one_task`.
  Verificar: manual, añadir una tarea normal y una vacía (error). · Plan: paso 13
- [ ] Opción 2: llamar a `print_list`.
  Verificar: manual, las tareas añadidas salen numeradas. · Plan: paso 13
- [ ] Opción 3: si la lista está vacía, avisar `No hay tareas para borrar.` y volver sin pedir número.
  Verificar: manual, con lista vacía no pide número. · Plan: paso 14
- [ ] Opción 3: mostrar lista, pedir número con `int()` dentro de `try/except ValueError` y llamar a `delete_task`.
  Verificar: manual con `abc`, un número fuera de rango y uno válido. · Plan: paso 14
- [ ] Opción 4: llamar a `save_todos`.
  Verificar: manual, aparece el mensaje y se actualiza `todos.csv`. · Plan: paso 15
- [ ] Opción 5: llamar a `load_todos`.
  Verificar: manual, añadir sin guardar y cargar; la tarea nueva desaparece. · Plan: paso 15
- [ ] Llamar a `load_todos()` antes del bucle.
  Verificar: manual, al abrir aparecen las tareas guardadas. · Plan: paso 16
- [ ] Llamar a `save_todos()` en la opción 6 antes de despedirse.
  Verificar: manual, añadir, salir con `6`, reabrir y la tarea sigue. · Plan: paso 16

## Revisión final

- [ ] Ejecutar todas las pruebas.
  Verificar: `python3 test.py` pasa las 10. · Plan: paso 17
- [ ] Repasar en la terminal los casos límite de la sección 7 del spec.
  Verificar: cada caso se comporta como dice la tabla. · Plan: paso 17
- [ ] Hacer las 4 comprobaciones manuales de la sección 8 del spec.
  Verificar: las 4 se cumplen. · Plan: paso 17
- [ ] Revisar `git status`.
  Verificar: `todos.csv` no aparece. · Plan: paso 17
