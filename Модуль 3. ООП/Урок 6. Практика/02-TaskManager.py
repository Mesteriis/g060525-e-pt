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
    pass


class TaskManager:
    """
    Класс-менеджер для управления списком задач.
    Хранит задачи в приватном списке __tasks.
    """
    pass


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
