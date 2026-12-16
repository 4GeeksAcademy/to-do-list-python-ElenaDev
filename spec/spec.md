# Spec: Todo List CLI con Python

## 1. Objetivo

Herramienta de terminal para que un equipo de logística gestione sus tareas pendientes: añadirlas, verlas numeradas, borrarlas por posición y guardarlas/cargarlas desde `todos.csv`.

## 2. Alcance

**Entra:**
- Añadir una tarea por título.
- Mostrar las tareas con su posición (empezando en 1).
- Eliminar una tarea por su posición.
- Guardar las tareas en `todos.csv` y volver a cargarlas.
- Menú interactivo en bucle.
- Validación de entradas del usuario.

**No entra:**
- Editar tareas (el flujo es borrar y volver a crear).
- Fechas, prioridades, estados o cualquier dato aparte del título.
- Varios usuarios o varios archivos.
- Librerías externas o clases.

## 3. Estructura de archivos

| Archivo | Papel |
|---|---|
| `main.py` | Todo el código: lista `todos`, las 5 funciones y el menú. |
| `test.py` | Pruebas `unittest` (contrato). No se modifica. |
| `todos.csv` | Se genera al guardar, en la carpeta desde la que se ejecuta. |
| `.gitignore` | Añadir `todos.csv` (son datos del usuario, no código). |
| `spec/spec.md` | Este documento. |

Todo el código vive en la raíz; `spec/` solo guarda documentación. Ejecutar desde la raíz del proyecto: `python3 main.py` · Pruebas: `python3 test.py` (así `todos.csv` se crea en la raíz).

## 4. Modelo de datos

**En memoria:** una lista global de strings, cada string es el título de una tarea. El orden de la lista es el orden que ve el usuario.

```
todos = ["Llamar al proveedor", "Revisar albaranes, muelle 3", "Cerrar turno"]
```

Posición para el usuario = índice de la lista + 1.

**En `todos.csv`:** cabecera `title` y una tarea por fila, escrito con el módulo `csv` (pone comillas a los títulos con comas). Codificación UTF-8, ruta relativa `todos.csv`.

```
title
Llamar al proveedor
"Revisar albaranes, muelle 3"
Cerrar turno
```

## 5. Contrato de las funciones

Ninguna función devuelve valor (devuelven `None`); todas trabajan sobre la lista global `todos`. Para modificarla se usan métodos de lista (`append`, `pop`, `clear`, `extend`), así no hace falta `global`.

| Función | Recibe | Qué hace | Imprime |
|---|---|---|---|
| `add_one_task(title)` | `title`: str | Quita espacios sobrantes (`strip`). Si queda vacío, no añade nada. Si no, lo añade al final de `todos`. | Error si el título está vacío. |
| `print_list()` | nada | Recorre `todos` y muestra cada tarea con su posición. | `1. Llamar al proveedor`, `2. ...`. Si está vacía: `No hay tareas pendientes.` |
| `delete_task(number_to_delete)` | `number_to_delete`: int, posición desde 1 | Si está entre 1 y `len(todos)`, elimina esa tarea. Si no, no toca la lista. | Error si la posición no existe. |
| `save_todos()` | nada | Escribe `todos.csv` (cabecera + una fila por tarea), sobrescribiendo el anterior. | Confirmación con el número de tareas guardadas. |
| `load_todos()` | nada | Si existe `todos.csv`, **reemplaza** el contenido de `todos` por las tareas del archivo (salta siempre la primera fila por posición, sin mirar su contenido, porque es la cabecera; también salta las filas vacías). Si no existe, deja `todos` como está y no falla. | Confirmación con el número de tareas cargadas, o aviso de que no hay archivo. |

## 6. Flujo del menú CLI

Va dentro de `if __name__ == "__main__":` para que `import main` no lo arranque.

1. Al arrancar: llamar a `load_todos()`.
2. Bucle: mostrar el menú y leer una opción.

```
1. Añadir tarea
2. Ver tareas
3. Borrar tarea
4. Guardar
5. Cargar
6. Salir
```

| Opción | Qué pasa |
|---|---|
| 1 | Pide el título con `input()` y llama a `add_one_task(title)`. |
| 2 | Llama a `print_list()`. |
| 3 | Si la lista está vacía, avisa (`No hay tareas para borrar.`) y vuelve al menú sin pedir número. Si no, muestra la lista, pide el número, lo convierte a `int` y llama a `delete_task(n)`. Si no es un número, avisa y vuelve al menú. |
| 4 | Llama a `save_todos()`. |
| 5 | Llama a `load_todos()` (descarta los cambios no guardados). |
| 6 | Llama a `save_todos()`, se despide y sale del bucle. |
| otra | Mensaje `Opción no válida.` y vuelve al menú. |

## 7. Casos límite y errores

| Caso | Comportamiento |
|---|---|
| Título vacío o solo espacios | No se añade; mensaje de error. |
| Título con comas | Se guarda y carga igual gracias al módulo `csv`. |
| Borrar con lista vacía | El menú avisa y vuelve sin pedir número; no rompe. |
| Tarea cuyo título es `title` | Se carga bien: la cabecera se salta por posición (primera fila), no por su texto. |
| Número fuera de rango (0, negativo, mayor que el total) | Mensaje de error; la lista no cambia. |
| Texto en vez de número al borrar | `int()` dentro de `try/except ValueError`; aviso y vuelta al menú. |
| Opción de menú desconocida | `Opción no válida.` |
| `todos.csv` no existe al cargar | Aviso; `todos` no cambia; no hay excepción. |
| `todos.csv` con filas vacías | Se ignoran. |

## 8. Criterios de aceptación

`python3 test.py` pasa las 10 pruebas:

| Prueba | Criterio |
|---|---|
| `test_add_one_task_adds_title` | `add_one_task` añade el título a `todos`. |
| `test_add_many_tasks_keeps_order` | Las tareas quedan en el orden en que se añadieron. |
| `test_print_list_shows_numbered_tasks` | `print_list` muestra posición y título, en orden. |
| `test_delete_task_removes_correct_one` | `delete_task(2)` borra la segunda tarea (posición desde 1). |
| `test_delete_first_and_last` | Se puede borrar la primera y la última. |
| `test_delete_invalid_number_does_not_crash` | Posición inexistente: no rompe y no cambia la lista. |
| `test_save_creates_csv_file` | `save_todos` crea `todos.csv` en la carpeta actual. |
| `test_save_and_load_round_trip` | Guardar y cargar devuelve exactamente las mismas tareas, incluso con comas. |
| `test_load_replaces_current_list` | `load_todos` reemplaza la lista, no añade al final. |
| `test_load_without_file_does_not_crash` | Cargar sin archivo no rompe y deja la lista vacía. |

Además (comprobación manual):
- `import main` no arranca el menú.
- Al abrir el programa aparecen las tareas guardadas la última vez.
- Al salir con la opción 6 se guardan los cambios.
- `todos.csv` aparece en `.gitignore` y no sale en `git status`.
