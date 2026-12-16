# Plan de implementación: Todo List CLI

Basado en [spec.md](spec.md). Todo el código va en `main.py`; todos los comandos se ejecutan desde la raíz del proyecto.

**Cómo probar un paso:** ejecutar solo las pruebas del paso con

```
python3 -m unittest -v test.TodoListTests.<nombre_de_la_prueba>
```

Mientras falten funciones, `python3 test.py` mostrará errores en las pruebas de las funciones que aún no existen. Es normal; solo cuentan las pruebas del paso actual.

## Pasos

1. **Preparar `main.py`.**
   Borrar `print("Hello World")` y añadir `import csv` al principio.
   - Toca: inicio de `main.py`.
   - Comprobar: `python3 main.py` no imprime nada y no da error.

2. **Crear la lista global `todos`.**
   Una lista vacía a nivel de módulo, fuera de cualquier función.
   - Toca: `todos`.
   - Comprobar: `python3 -c "import main; print(main.todos)"` imprime `[]`.

3. **`add_one_task`: añadir al final.**
   Añadir el título a `todos` con `append`, sin validar todavía.
   - Toca: `add_one_task(title)`.
   - Comprobar: pasan `test_add_one_task_adds_title` y `test_add_many_tasks_keeps_order`.

4. **`add_one_task`: validar título vacío.**
   Aplicar `strip()`; si queda vacío, imprimir un error y no añadir.
   - Toca: `add_one_task(title)`.
   - Comprobar: siguen pasando las 2 pruebas del paso 3. Manual: `python3 -c "import main; main.add_one_task('   '); print(main.todos)"` muestra el error y `[]`.

5. **`print_list`.**
   Recorrer `todos` y mostrar `1. título`, `2. título`…; si está vacía, `No hay tareas pendientes.`
   - Toca: `print_list()`.
   - Comprobar: pasa `test_print_list_shows_numbered_tasks`. Manual: `python3 -c "import main; main.print_list()"` muestra el mensaje de lista vacía.

6. **`delete_task`: borrar por posición.**
   Convertir la posición del usuario (desde 1) a índice (restar 1) y borrar con `pop`.
   - Toca: `delete_task(number_to_delete)`.
   - Comprobar: pasan `test_delete_task_removes_correct_one` y `test_delete_first_and_last`.

7. **`delete_task`: posición inexistente.**
   Si el número no está entre 1 y `len(todos)`, imprimir un error y no tocar la lista.
   - Toca: `delete_task(number_to_delete)`.
   - Comprobar: pasa `test_delete_invalid_number_does_not_crash`. Manual: probar `0`, `-1` y un número mayor que el total; la lista no cambia.

8. **Añadir `todos.csv` a `.gitignore`.**
   Va antes de guardar para que el archivo nunca aparezca en git.
   - Toca: `.gitignore`.
   - Comprobar: después del paso 9, `git status` no muestra `todos.csv`.

9. **`save_todos`.**
   Abrir `todos.csv` en modo escritura (`newline=""`, `encoding="utf-8"`), escribir la cabecera `title` y una fila por tarea con `csv.writer`; imprimir cuántas se guardaron.
   - Toca: `save_todos()`.
   - Comprobar: pasa `test_save_creates_csv_file`. Manual: guardar `"Uno"` y `"Dos, con coma"` con `python3 -c`, abrir `todos.csv` y ver la cabecera y las comillas en el segundo título.

10. **`load_todos`: sin archivo.**
    Envolver la apertura de `todos.csv` en `try/except FileNotFoundError`; si no existe, avisar y dejar `todos` como está.
    - Toca: `load_todos()`.
    - Comprobar: pasa `test_load_without_file_does_not_crash`.

11. **`load_todos`: leer el archivo.**
    Con `csv.reader`, saltar la primera fila por posición (cabecera) y las filas vacías; vaciar `todos` con `clear` y llenarla con `extend`; imprimir cuántas se cargaron.
    - Toca: `load_todos()`.
    - Comprobar: pasan `test_save_and_load_round_trip` y `test_load_replaces_current_list`. Manual: guardar una tarea llamada `title`, cargar y comprobar que sigue en la lista.

12. **Esqueleto del menú.**
    Dentro de `if __name__ == "__main__":`, un bucle que muestra las 6 opciones y lee una. Por ahora solo funcionan `6` (salir) y la opción desconocida (`Opción no válida.`).
    - Toca: bloque `if __name__ == "__main__":`.
    - Comprobar: siguen pasando todas las pruebas (`import main` no arranca el menú). Manual: `python3 main.py`, escribir `9` y luego `6`.

13. **Opciones 1 y 2 del menú.**
    `1` pide el título con `input()` y llama a `add_one_task`; `2` llama a `print_list`.
    - Toca: menú.
    - Comprobar: manual: añadir dos tareas, una vacía (debe dar error), y listarlas.

14. **Opción 3 del menú.**
    Si la lista está vacía, avisar (`No hay tareas para borrar.`) y volver. Si no, mostrar la lista, pedir el número, convertirlo con `int()` dentro de `try/except ValueError` y llamar a `delete_task`.
    - Toca: menú.
    - Comprobar: manual: borrar con la lista vacía (no pide número), escribir `abc` (avisa), un número fuera de rango (error) y uno válido (borra).

15. **Opciones 4 y 5 del menú.**
    `4` llama a `save_todos`; `5` llama a `load_todos`.
    - Toca: menú.
    - Comprobar: manual: añadir, guardar, añadir otra, cargar; la última desaparece.

16. **Cargar al arrancar y guardar al salir.**
    Llamar a `load_todos()` antes del bucle y a `save_todos()` en la opción 6, antes de despedirse.
    - Toca: menú.
    - Comprobar: manual: añadir una tarea, salir con `6`, volver a abrir; la tarea aparece.

17. **Revisión completa.**
    - `python3 test.py`: pasan las 10 pruebas.
    - Repasar en la terminal todos los casos de la sección 7 del spec.
    - Comprobar las 4 verificaciones manuales de la sección 8 del spec.
    - `git status`: `todos.csv` no aparece.
