# Класс TodoList — список задач с автонумерацией
# Методы:
#   __setitem__(task_id, text) — добавить или изменить задачу.
#       Если task_id = None → присвоить следующий свободный номер.
#   __getitem__(task_id) — получить текст задачи.
#   __delitem__(task_id) — удалить задачу.
#       Номера задач не перераспределяются.
#   show_all() — вывести все задачи в формате "{id}: {text}"
#       по возрастанию id.
#
# Идея: модель списка дел с автонумерацией задач,
# как в приложениях для управления задачами.

class TodoList:
    def __init__(self):
        self._tasks = {}
        self._next_id = 1  # Счётчик для автонумерации

    def __setitem__(self, task_id, text):
        """Добавить или изменить задачу.
        Если task_id = None → присвоить следующий свободный номер."""
        if task_id is None:
            task_id = self._next_id
            self._next_id += 1
        self._tasks[task_id] = text

    def __getitem__(self, task_id):
        """Получить текст задачи."""
        return self._tasks.get(task_id, "[задача не найдена]")

    def __delitem__(self, task_id):
        """Удалить задачу."""
        if task_id in self._tasks:
            del self._tasks[task_id]
        else:
            print(f"Задача {task_id} отсутствует")

    def show_all(self):
        """Вывести все задачи по возрастанию id."""
        for tid in sorted(self._tasks.keys()):
            print(f"{tid}: {self._tasks[tid]}")


# ===== Пример использования =====
todo = TodoList()

# Добавляем задачи с автонумерацией
todo[None] = "Купить молоко"
todo[None] = "Сделать домашнее задание"
todo[None] = "Позвонить другу"

# Добавляем задачу с конкретным id
todo[10] = "Оплатить коммуналку"

# Выводим все задачи
todo.show_all()

# Получаем задачу
print(todo[2])  # Сделать домашнее задание

# Удаляем задачу
del todo[1]

# Повторно выводим
todo.show_all()