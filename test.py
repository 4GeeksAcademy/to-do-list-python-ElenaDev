"""
Pruebas para el Todo List CLI.

Ejecutar con:  python3 test.py

Lo que estas pruebas esperan de main.py:
  - Una lista global llamada `todos` con los títulos de las tareas (strings).
  - Las funciones: add_one_task(title), print_list(), delete_task(number_to_delete),
    save_todos() y load_todos().
  - delete_task usa la posición que ve el usuario (empieza en 1).
  - El menú interactivo va dentro de `if __name__ == "__main__":`
    para que importar main.py no lo arranque.
"""

import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout

import main


class TodoListTests(unittest.TestCase):

    def setUp(self):
        # Cada prueba empieza con la lista vacía y en una carpeta temporal,
        # para no tocar tu todos.csv real.
        main.todos.clear()
        self.original_dir = os.getcwd()
        self.temp_dir = tempfile.TemporaryDirectory()
        os.chdir(self.temp_dir.name)

    def tearDown(self):
        os.chdir(self.original_dir)
        self.temp_dir.cleanup()

    # --- add_one_task ---------------------------------------------------

    def test_add_one_task_adds_title(self):
        main.add_one_task("Llamar al proveedor")
        self.assertEqual(main.todos, ["Llamar al proveedor"])

    def test_add_many_tasks_keeps_order(self):
        for title in ["Uno", "Dos", "Tres"]:
            main.add_one_task(title)
        self.assertEqual(main.todos, ["Uno", "Dos", "Tres"])

    # --- print_list -----------------------------------------------------

    def test_print_list_shows_numbered_tasks(self):
        main.add_one_task("Revisar albaranes")
        main.add_one_task("Cerrar turno")
        output = io.StringIO()
        with redirect_stdout(output):
            main.print_list()
        text = output.getvalue()
        self.assertIn("1", text)
        self.assertIn("Revisar albaranes", text)
        self.assertIn("2", text)
        self.assertIn("Cerrar turno", text)
        self.assertLess(text.index("Revisar albaranes"), text.index("Cerrar turno"))

    # --- delete_task ----------------------------------------------------

    def test_delete_task_removes_correct_one(self):
        for title in ["A", "B", "C"]:
            main.add_one_task(title)
        main.delete_task(2)
        self.assertEqual(main.todos, ["A", "C"])

    def test_delete_first_and_last(self):
        for title in ["A", "B", "C"]:
            main.add_one_task(title)
        main.delete_task(1)
        main.delete_task(2)
        self.assertEqual(main.todos, ["B"])

    def test_delete_invalid_number_does_not_crash(self):
        main.add_one_task("A")
        with redirect_stdout(io.StringIO()):
            main.delete_task(5)
        self.assertEqual(main.todos, ["A"])

    # --- save_todos / load_todos ----------------------------------------

    def test_save_creates_csv_file(self):
        main.add_one_task("Tarea guardada")
        main.save_todos()
        self.assertTrue(os.path.exists("todos.csv"))

    def test_save_and_load_round_trip(self):
        tasks = ["Primera", "Segunda, con coma", "Tercera"]
        for title in tasks:
            main.add_one_task(title)
        main.save_todos()

        main.todos.clear()
        main.load_todos()
        self.assertEqual(main.todos, tasks)

    def test_load_replaces_current_list(self):
        main.add_one_task("Guardada")
        main.save_todos()
        main.add_one_task("Sin guardar")

        main.load_todos()
        self.assertEqual(main.todos, ["Guardada"])

    def test_load_without_file_does_not_crash(self):
        with redirect_stdout(io.StringIO()):
            main.load_todos()
        self.assertEqual(main.todos, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
