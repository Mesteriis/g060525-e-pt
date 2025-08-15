# Задание 3: Экспорт задач
# Описание:
#
# Нужно реализовать возможность экспорта задач в разные форматы.
# Для этого создайте несколько классов экспортёров с одинаковым методом export(tasks).
#
# Требования:
#
# 1. Реализовать классы:
#    - TextExporter — экспорт в текстовый формат (выводит каждую задачу на новой строке).
#    - JSONExporter — экспорт в JSON (использовать модуль json).
#    - CSVExporter — экспорт в CSV (использовать модуль csv).
# 2. У каждого класса есть метод export(self, tasks), который принимает список объектов Task.
# 3. Реализовать функцию export_tasks(manager, exporter), которая вызывает exporter.export(...) для задач менеджера.
# 4. Экспортёр может быть любого класса, у которого есть метод export — использовать полиморфизм.

import json
import csv
from typing import List, Optional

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



# ---------- Вспомогательная функция: преобразование Task -> dict ----------
def task_to_dict(task: "Task") -> dict:
    """
    Безопасно получаем данные из Task:
    - title, description берём через get_info()
    - status берём из защищённого атрибута _status (так как он protected, а не private)
      В реальном коде лучше было бы иметь геттер для статуса.
    """
    title, description = task.get_info()
    status = getattr(task, "_status", None)  # на случай, если поле переименуют
    return {
        "title": title,
        "description": description,
        "status": status
    }


# ======================= Экспортёры =======================

class TextExporter:
    """
    Экспорт в простой текст:
    - Если указан filepath -> пишем в файл
    - Иначе -> печатаем в консоль
    Каждая задача на новой строке (через str(task)).
    """
    def __init__(self, filepath: str | None = None):
        self.filepath = filepath

    def export(self, tasks: List["Task"]) -> None:
        lines = [str(t) for t in tasks]  # у Task определён __str__
        output = "\n".join(lines) if lines else "(пока задач нет)"

        if self.filepath:
            with open(self.filepath, "w", encoding="utf-8") as f:
                f.write(output + "\n")
            print(f"[TextExporter] Записано {len(lines)} строк в {self.filepath}")
        else:
            print("[TextExporter] Результат:")
            print(output)


class JSONExporter:
    """
    Экспорт в JSON-файл. Формат: список словарей {title, description, status}.
    """
    def __init__(self, filepath: str):
        self.filepath = filepath

    def export(self, tasks: List["Task"]) -> None:
        data = [task_to_dict(t) for t in tasks]
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"[JSONExporter] Экспортировано {len(data)} задач в {self.filepath}")


class CSVExporter:
    """
    Экспорт в CSV-файл. Заголовки: title, description, status.
    """
    def __init__(self, filepath: str):
        self.filepath = filepath

    def export(self, tasks: List["Task"]) -> None:
        fieldnames = ["title", "description", "status"]
        with open(self.filepath, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for t in tasks:
                writer.writerow(task_to_dict(t))
        print(f"[CSVExporter] Экспортировано {len(tasks)} задач в {self.filepath}")


# ======================= Полиморфная функция =======================

def export_tasks(manager: "TaskManager", exporter) -> None:
    """
    Полиморфия: 'exporter' может быть любым объектом с методом export(tasks).
    Достаём задачи из менеджера и передаём экспортёру.

    В идеале у TaskManager должен быть публичный метод get_tasks(), возвращающий копию списка.
    Если его нет (в предыдущем задании мы его не добавляли), используем Name Mangling
    для учебных целей (не рекомендуется в боевом коде).
    """
    # Попробуем честно: использовать публичный геттер, если он есть.
    if hasattr(manager, "get_tasks"):
        tasks = list(manager.get_tasks())  # предполагаемая копия
    else:
        # Учебный "костыль": достаём приватный список по имени с манглингом.
        tasks = list(getattr(manager, "_TaskManager__tasks", []))

    # Проверим, что у экспортёра есть нужный метод.
    if not hasattr(exporter, "export"):
        raise TypeError("exporter должен иметь метод export(tasks)")

    exporter.export(tasks)


# ----------------------- Пример использования -----------------------
if __name__ == "__main__":
    # Мини-setup: предполагаем, что Task/TaskManager взяты из предыдущих заданий
    t1 = Task("Сделать отчёт", "Финансовый отчёт за месяц", status="в работе")
    t2 = Task("Позвонить клиенту", "Уточнить детали поставки")
    t3 = Task.create_with_default()

    manager = TaskManager()
    manager.add_task(t1)
    manager.add_task(t2)
    manager.add_task(t3)

    # 1) Текст в консоль
    export_tasks(manager, TextExporter())

    # 2) Текст в файл
    export_tasks(manager, TextExporter("tasks.txt"))

    # 3) JSON
    export_tasks(manager, JSONExporter("tasks.json"))

    # 4) CSV
    export_tasks(manager, CSVExporter("tasks.csv"))
