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
    pass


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

