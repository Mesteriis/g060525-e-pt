# Задание 1: Базовый класс Task
# Описание:
#
# Реализуйте класс Task, представляющий задачу.
# Каждая задача должна содержать:
#   - название (title)
#   - описание (description)
#   - статус (status) — по умолчанию "новая"
#
# Требования:
#
# 1. Атрибуты title и description должны быть приватными.
# 2. Статус хранить в защищённом атрибуте _status.
# 3. Реализовать методы:
#    - __init__(self, title, description) — инициализация задачи.
#    - __str__(self) — возвращает строку вида: "Задача: <название> — <статус>".
#    - set_status(self, new_status) — меняет статус (строка, не пустая).
#    - get_info(self) — возвращает название и описание.
# 4. Добавить @classmethod create_with_default(cls) — создаёт задачу с дефолтным названием и описанием.
# 5. Добавить @staticmethod validate_status(status) — проверяет, что статус — непустая строка.

class Task:
    def __init__(self, title, description):
        self.__title = title
        self.__description = description
        self._status = "new"

    @title.setter
    def title(self, title):
        self.__title = title

    @description.setter
    def description(self, description):
        self.__description = description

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


# Пример использования
if __name__ == "__main__":
    t1 = Task("Сделать отчёт", "Финансовый отчёт за месяц")
    print(t1)                          # Задача: Сделать отчёт — новая
    print(t1.get_info())               # ('Сделать отчёт', 'Финансовый отчёт за месяц')

    t1.set_status("в работе")
    print(t1)                          # Задача: Сделать отчёт — в работе

    t2 = Task.create_with_default()
    print(t2)                          # Задача: Новая задача — новая

    # Демонстрация ошибок:
    try:
        t1.set_status("")              # ошибка валидации
    except ValueError as e:
        print("Ошибка:", e)

