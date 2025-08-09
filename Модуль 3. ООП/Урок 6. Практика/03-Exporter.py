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
    pass

class TaskManager:
    """
    Класс-менеджер для управления списком задач.
    Хранит задачи в приватном списке __tasks.
    """
    pass

# ---------- Вспомогательная функция: преобразование Task -> dict ----------
def task_to_dict(task: "Task") -> dict:
    """
    Безопасно получаем данные из Task:
    - title, description берём через get_info()
    - status берём из защищённого атрибута _status (так как он protected, а не private)
      В реальном коде лучше было бы иметь геттер для статуса.
    """
    pass


# ======================= Экспортёры =======================

class TextExporter:
    """
    Экспорт в простой текст:
    - Если указан filepath -> пишем в файл
    - Иначе -> печатаем в консоль
    Каждая задача на новой строке (через str(task)).
    """
    pass


class JSONExporter:
    """
    Экспорт в JSON-файл. Формат: список словарей {title, description, status}.
    """
    pass


class CSVExporter:
    """
    Экспорт в CSV-файл. Заголовки: title, description, status.
    """
    pass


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
    pass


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
