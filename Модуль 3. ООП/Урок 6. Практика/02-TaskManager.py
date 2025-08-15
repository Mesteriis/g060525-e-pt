# Задание 2: Класс TaskManager
# Описание:
#
# Реализуйте класс TaskManager для управления списком задач.
#
# Требования:
#
# 1. Хранить задачи в приватном списке __tasks.
# 2. Методы:
#    - add_task(self, task) — добавляет задачу в список.
#    - remove_task(self, title) — удаляет задачу по названию.
#    - list_tasks(self) — выводит все задачи с помощью print().
#    - find_task(self, title) — возвращает задачу по названию или None.
# 3. Реализовать __str__(self) для удобного вывода: "TaskManager: <количество задач> задач".
# 4. Добавить метод clear_tasks(self) — очищает список задач.
# 5. Сделать так, чтобы при удалении объекта TaskManager (__del__) выводилось сообщение "Менеджер удалён".

from typing import Optional, List


class Task:
    """
    Базовый класс задачи.
    Приватные атрибуты: __title, __description
    Защищённый атрибут: _status (по умолчанию "новая")
    """

    def __init__(self, title: str, description: str, status: str = "новая"):
        # используем сет-подобную валидацию внутри конструктора
        if not isinstance(title, str) or not title.strip():
            raise ValueError("title должен быть непустой строкой")
        if not isinstance(description, str) or not description.strip():
            raise ValueError("description должен быть непустой строкой")
        if not self.validate_status(status):
            raise ValueError("status должен быть непустой строкой")

        self.__title = title.strip()          # приватно
        self.__description = description.strip()  # приватно
        self._status = status.strip()         # защищённо

    def __str__(self) -> str:
        """Красивое текстовое представление задачи."""
        return f"Задача: {self.__title} — {self._status}"

    # --- Бизнес-методы ---

    def set_status(self, new_status: str) -> None:
        """
        Меняет статус задачи. Принимает непустую строку.
        """
        if not self.validate_status(new_status):
            raise ValueError("new_status должен быть непустой строкой")
        self._status = new_status.strip()

    def get_info(self) -> tuple[str, str]:
        """
        Возвращает кортеж (title, description).
        Обратите внимание: напрямую приватные поля не отдаём на запись.
        """
        return self.__title, self.__description

    # --- Вспомогательные конструкторы и валидаторы ---

    @classmethod
    def create_with_default(cls):
        """
        Фабричный метод: создаёт задачу с дефолтными значениями.
        Статус по умолчанию — "новая".
        """
        return cls("Новая задача", "Описание по умолчанию")

    @staticmethod
    def validate_status(status) -> bool:
        """
        Проверяет, что статус — непустая строка (минимальная валидация).
        """
        return isinstance(status, str) and bool(status.strip())


class TaskManager:
    """
    Класс-менеджер для управления списком задач.
    Хранит задачи в приватном списке __tasks.
    """

    def __init__(self):
        # Приватное хранилище задач (name mangling -> _TaskManager__tasks)
        self.__tasks: List[Task] = []

    # ---------- Базовые операции ----------

    def add_task(self, task: "Task") -> None:
        """
        Добавляет задачу в список.
        Небольшая защита от неправильного типа.
        """
        if not isinstance(task, Task):
            raise TypeError("Можно добавлять только объекты класса Task")
        self.__tasks.append(task)

    def remove_task(self, title: str) -> bool:
        """
        Удаляет ПЕРВУЮ найденную задачу с указанным названием.
        Возвращает True, если задача удалена, иначе False.
        """
        idx = self._find_index_by_title(title)
        if idx is None:
            return False
        # Удаляем по индексу
        self.__tasks.pop(idx)
        return True

    def list_tasks(self) -> None:
        """
        Печатает все задачи построчно.
        Если задач нет — выводит понятное сообщение.
        """
        if not self.__tasks:
            print("Список задач пуст.")
            return

        for i, task in enumerate(self.__tasks, start=1):
            print(f"{i}. {task}")  # у Task определён __str__

    def find_task(self, title: str) -> Optional["Task"]:
        """
        Возвращает ПЕРВУЮ задачу по названию или None, если не найдено.
        """
        for task in self.__tasks:
            task_title, _ = task.get_info()  # get_info() -> (title, description)
            if task_title == title:
                return task
        return None

    # ---------- Доп. требования ----------

    def __str__(self) -> str:
        """
        Удобное строковое представление менеджера.
        """
        return f"TaskManager: {len(self.__tasks)} задач"

    def clear_tasks(self) -> None:
        """
        Полностью очищает список задач.
        """
        self.__tasks.clear()

    def __del__(self):
        """
        Сообщение при удалении объекта менеджера (для учебной демонстрации).
        """
        print("Менеджер удалён")

    # ---------- Вспомогательные методы (protected) ----------

    def _find_index_by_title(self, title: str) -> Optional[int]:
        """
        Возвращает индекс ПЕРВОЙ задачи с заданным названием или None.
        Отдельный метод — чтобы не дублировать логику в find/remove.
        """
        for i, task in enumerate(self.__tasks):
            task_title, _ = task.get_info()
            if task_title == title:
                return i
        return None


# ----------------- Пример использования -----------------
if __name__ == "__main__":
    # Мини-демо: предполагаем, что класс Task уже определён как в задании 1
    t1 = Task("Сделать отчёт", "Финансовый отчёт за месяц")
    t2 = Task("Позвонить клиенту", "Уточнить детали поставки", status="в работе")
    t3 = Task.create_with_default()

    m = TaskManager()
    print(m)                # TaskManager: 0 задач
    m.list_tasks()          # Список задач пуст.

    m.add_task(t1)
    m.add_task(t2)
    m.add_task(t3)

    print(m)                # TaskManager: 3 задач
    m.list_tasks()          # Печать всех задач

    # Поиск задачи
    found = m.find_task("Позвонить клиенту")
    print("Найдена:" if found else "Не найдена:", found)

    # Удаление по названию
    ok = m.remove_task("Сделать отчёт")
    print("Удалено:", ok)
    m.list_tasks()

    # Очистка
    m.clear_tasks()
    print(m)                # TaskManager: 0 задач
