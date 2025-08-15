# Задание 4 (*): Классы Project и расширенный TaskManager
# Описание:
#
# Добавьте поддержку проектов в TaskTracker.
# Каждый проект хранит свои задачи, но задачи по-прежнему можно искать и удалять через TaskManager.
#
# Требования:
#
# 1. Создать класс Project:
#    - Атрибут name (название проекта, строка).
#    - Приватный список __tasks.
#    - Методы:
#        add_task(self, task) — добавляет задачу в проект.
#        list_tasks(self) — выводит задачи проекта.
#        get_tasks(self) — возвращает список задач (для использования в менеджере).
#    - __str__(self) — возвращает строку вида: "Проект <название>: <кол-во задач> задач".
#
# 2. Доработать класс TaskManager:
#    - Приватный список __projects.
#    - Метод add_project(self, project) — добавляет проект в менеджер.
#    - Метод list_all_tasks(self) — выводит задачи из всех проектов.
#    - Метод find_task_global(self, title) — ищет задачу по всем проектам.
#
# 3. Убедитесь, что классы по-прежнему используют инкапсуляцию и полиморфизм.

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


class Project:
    """
    Проект с собственным списком задач.
    Инкапсуляция: задачи храним в приватном списке __tasks.
    """

    def __init__(self, name: str):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Название проекта должно быть непустой строкой")
        self.name: str = name.strip()
        self.__tasks: List[Task] = []

    def add_task(self, task: "Task") -> None:
        """Добавляет задачу в проект (проверяем тип)."""
        if not isinstance(task, Task):
            raise TypeError("Можно добавлять только объекты класса Task")
        self.__tasks.append(task)

    def list_tasks(self) -> None:
        """Печатает задачи проекта построчно."""
        if not self.__tasks:
            print(f"Проект {self.name}: задач нет.")
            return
        print(f"=== {self.name} ===")
        for i, task in enumerate(self.__tasks, start=1):
            print(f"{i}. {task}")  # у Task реализован __str__

    def get_tasks(self) -> List["Task"]:
        """
        Возвращает КОПИЮ списка задач.
        Это важно для инкапсуляции: внешний код не может напрямую мутировать внутренний список.
        """
        return list(self.__tasks)

    def __str__(self) -> str:
        return f"Проект {self.name}: {len(self.__tasks)} задач"


class TaskManager:
    """
    Расширенный менеджер:
    - по-прежнему хранит одиночные задачи (для совместимости со Заданием 2),
    - дополнительно хранит проекты и умеет работать по всем проектам сразу.
    """

    def __init__(self):
        # Одиночные задачи (как в задании 2)
        self.__tasks: List[Task] = []
        # Новое: список проектов
        self.__projects: List[Project] = []

    # ---- Блок совместимости с Заданием 2 (задачи без проекта) ----

    def add_task(self, task: "Task") -> None:
        if not isinstance(task, Task):
            raise TypeError("Можно добавлять только объекты класса Task")
        self.__tasks.append(task)

    def remove_task(self, title: str) -> bool:
        idx = self._find_index_by_title(title)
        if idx is None:
            return False
        self.__tasks.pop(idx)
        return True

    def list_tasks(self) -> None:
        if not self.__tasks:
            print("Список одиночных задач пуст.")
            return
        print("=== Одиночные задачи ===")
        for i, task in enumerate(self.__tasks, start=1):
            print(f"{i}. {task}")

    def find_task(self, title: str) -> Optional["Task"]:
        for task in self.__tasks:
            t_title, _ = task.get_info()
            if t_title == title:
                return task
        return None

    def __str__(self) -> str:
        return f"TaskManager: {len(self.__tasks)} одиночных задач, {len(self.__projects)} проектов"

    def clear_tasks(self) -> None:
        self.__tasks.clear()

    def __del__(self):
        print("Менеджер удалён")

    def _find_index_by_title(self, title: str) -> Optional[int]:
        for i, task in enumerate(self.__tasks):
            t_title, _ = task.get_info()
            if t_title == title:
                return i
        return None

    # ---- Новое: работа с проектами ----

    def add_project(self, project: Project) -> None:
        """Добавляет проект, запрещая дубликаты имён."""
        if not isinstance(project, Project):
            raise TypeError("Можно добавлять только объекты класса Project")
        if any(p.name == project.name for p in self.__projects):
            raise ValueError(f"Проект с именем '{project.name}' уже существует")
        self.__projects.append(project)

    def list_all_tasks(self) -> None:
        """
        Выводит задачи из всех проектов + одиночные задачи (для наглядности).
        """
        printed_any = False

        # Сначала проекты
        for project in self.__projects:
            tasks = project.get_tasks()
            print(f"=== {project.name} ===")
            if tasks:
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")
            else:
                print("(пока задач нет)")
            printed_any = True

        # Затем одиночные задачи
        if self.__tasks:
            print("=== Одиночные задачи ===")
            for i, task in enumerate(self.__tasks, start=1):
                print(f"{i}. {task}")
            printed_any = True

        if not printed_any:
            print("Задач нет ни в проектах, ни среди одиночных.")

    def find_task_global(self, title: str) -> Optional["Task"]:
        """
        Ищет первую задачу по названию:
        - среди одиночных,
        - затем по всем проектам.
        Возвращает Task или None.
        """
        # Поиск среди одиночных
        t = self.find_task(title)
        if t:
            return t

        # Поиск по проектам
        for project in self.__projects:
            for task in project.get_tasks():
                t_title, _ = task.get_info()
                if t_title == title:
                    return task
        return None

    # Не обязательно, но полезно
    def remove_project(self, name: str) -> bool:
        """Удаляет проект по имени. Возвращает True/False."""
        for i, p in enumerate(self.__projects):
            if p.name == name:
                self.__projects.pop(i)
                return True
        return False

    # Удобный геттер для экспорта (копии списков)
    def get_all_tasks(self) -> List["Task"]:
        """Возвращает список всех задач (копии) из проектов и одиночных."""
        all_tasks: List[Task] = []
        all_tasks.extend(self.__tasks)
        for p in self.__projects:
            all_tasks.extend(p.get_tasks())
        return all_tasks


# --------------------- Пример использования ---------------------
if __name__ == "__main__":
    # Примерные задачи
    t1 = Task("Сделать отчёт", "Финансовый отчёт за месяц", status="в работе")
    t2 = Task("Позвонить клиенту", "Уточнить детали поставки")
    t3 = Task.create_with_default()

    # Проекты
    p1 = Project("Учебный план")
    p1.add_task(Task("Подготовить темы", "Сверстать программу"))
    p1.add_task(Task("Собрать материалы", "Слайды, примеры кода"))

    p2 = Project("Проект-2")
    p2.add_task(Task("Фича A", "Реализовать основу"))
    p2.add_task(Task("Фича B", "Написать тесты"))

    # Менеджер
    tm = TaskManager()
    tm.add_task(t1)   # одиночная
    tm.add_task(t2)   # одиночная
    tm.add_task(t3)   # одиночная

    tm.add_project(p1)
    tm.add_project(p2)

    print(tm)                 # TaskManager: X одиночных задач, Y проектов
    tm.list_all_tasks()       # задачи из всех проектов + одиночные

    print("\nГлобальный поиск:")
    found = tm.find_task_global("Фича B")
    print("Найдена:" if found else "Не найдена:", found)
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


class Project:
    """
    Проект с собственным списком задач.
    Инкапсуляция: задачи храним в приватном списке __tasks.
    """

    def __init__(self, name: str):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Название проекта должно быть непустой строкой")
        self.name: str = name.strip()
        self.__tasks: List[Task] = []

    def add_task(self, task: "Task") -> None:
        """Добавляет задачу в проект (проверяем тип)."""
        if not isinstance(task, Task):
            raise TypeError("Можно добавлять только объекты класса Task")
        self.__tasks.append(task)

    def list_tasks(self) -> None:
        """Печатает задачи проекта построчно."""
        if not self.__tasks:
            print(f"Проект {self.name}: задач нет.")
            return
        print(f"=== {self.name} ===")
        for i, task in enumerate(self.__tasks, start=1):
            print(f"{i}. {task}")  # у Task реализован __str__

    def get_tasks(self) -> List["Task"]:
        """
        Возвращает КОПИЮ списка задач.
        Это важно для инкапсуляции: внешний код не может напрямую мутировать внутренний список.
        """
        return list(self.__tasks)

    def __str__(self) -> str:
        return f"Проект {self.name}: {len(self.__tasks)} задач"


class TaskManager:
    """
    Расширенный менеджер:
    - по-прежнему хранит одиночные задачи (для совместимости со Заданием 2),
    - дополнительно хранит проекты и умеет работать по всем проектам сразу.
    """

    def __init__(self):
        # Одиночные задачи (как в задании 2)
        self.__tasks: List[Task] = []
        # Новое: список проектов
        self.__projects: List[Project] = []

    # ---- Блок совместимости с Заданием 2 (задачи без проекта) ----

    def add_task(self, task: "Task") -> None:
        if not isinstance(task, Task):
            raise TypeError("Можно добавлять только объекты класса Task")
        self.__tasks.append(task)

    def remove_task(self, title: str) -> bool:
        idx = self._find_index_by_title(title)
        if idx is None:
            return False
        self.__tasks.pop(idx)
        return True

    def list_tasks(self) -> None:
        if not self.__tasks:
            print("Список одиночных задач пуст.")
            return
        print("=== Одиночные задачи ===")
        for i, task in enumerate(self.__tasks, start=1):
            print(f"{i}. {task}")

    def find_task(self, title: str) -> Optional["Task"]:
        for task in self.__tasks:
            t_title, _ = task.get_info()
            if t_title == title:
                return task
        return None

    def __str__(self) -> str:
        return f"TaskManager: {len(self.__tasks)} одиночных задач, {len(self.__projects)} проектов"

    def clear_tasks(self) -> None:
        self.__tasks.clear()

    def __del__(self):
        print("Менеджер удалён")

    def _find_index_by_title(self, title: str) -> Optional[int]:
        for i, task in enumerate(self.__tasks):
            t_title, _ = task.get_info()
            if t_title == title:
                return i
        return None

    # ---- Новое: работа с проектами ----

    def add_project(self, project: Project) -> None:
        """Добавляет проект, запрещая дубликаты имён."""
        if not isinstance(project, Project):
            raise TypeError("Можно добавлять только объекты класса Project")
        if any(p.name == project.name for p in self.__projects):
            raise ValueError(f"Проект с именем '{project.name}' уже существует")
        self.__projects.append(project)

    def list_all_tasks(self) -> None:
        """
        Выводит задачи из всех проектов + одиночные задачи (для наглядности).
        """
        printed_any = False

        # Сначала проекты
        for project in self.__projects:
            tasks = project.get_tasks()
            print(f"=== {project.name} ===")
            if tasks:
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")
            else:
                print("(пока задач нет)")
            printed_any = True

        # Затем одиночные задачи
        if self.__tasks:
            print("=== Одиночные задачи ===")
            for i, task in enumerate(self.__tasks, start=1):
                print(f"{i}. {task}")
            printed_any = True

        if not printed_any:
            print("Задач нет ни в проектах, ни среди одиночных.")

    def find_task_global(self, title: str) -> Optional["Task"]:
        """
        Ищет первую задачу по названию:
        - среди одиночных,
        - затем по всем проектам.
        Возвращает Task или None.
        """
        # Поиск среди одиночных
        t = self.find_task(title)
        if t:
            return t

        # Поиск по проектам
        for project in self.__projects:
            for task in project.get_tasks():
                t_title, _ = task.get_info()
                if t_title == title:
                    return task
        return None

    # Не обязательно, но полезно
    def remove_project(self, name: str) -> bool:
        """Удаляет проект по имени. Возвращает True/False."""
        for i, p in enumerate(self.__projects):
            if p.name == name:
                self.__projects.pop(i)
                return True
        return False

    # Удобный геттер для экспорта (копии списков)
    def get_all_tasks(self) -> List["Task"]:
        """Возвращает список всех задач (копии) из проектов и одиночных."""
        all_tasks: List[Task] = []
        all_tasks.extend(self.__tasks)
        for p in self.__projects:
            all_tasks.extend(p.get_tasks())
        return all_tasks


# --------------------- Пример использования ---------------------
if __name__ == "__main__":
    # Примерные задачи
    t1 = Task("Сделать отчёт", "Финансовый отчёт за месяц", status="в работе")
    t2 = Task("Позвонить клиенту", "Уточнить детали поставки")
    t3 = Task.create_with_default()

    # Проекты
    p1 = Project("Учебный план")
    p1.add_task(Task("Подготовить темы", "Сверстать программу"))
    p1.add_task(Task("Собрать материалы", "Слайды, примеры кода"))

    p2 = Project("Проект-2")
    p2.add_task(Task("Фича A", "Реализовать основу"))
    p2.add_task(Task("Фича B", "Написать тесты"))

    # Менеджер
    tm = TaskManager()
    tm.add_task(t1)   # одиночная
    tm.add_task(t2)   # одиночная
    tm.add_task(t3)   # одиночная

    tm.add_project(p1)
    tm.add_project(p2)

    print(tm)                 # TaskManager: X одиночных задач, Y проектов
    tm.list_all_tasks()       # задачи из всех проектов + одиночные

    print("\nГлобальный поиск:")
    found = tm.find_task_global("Фича B")
    print("Найдена:" if found else "Не найдена:", found)
