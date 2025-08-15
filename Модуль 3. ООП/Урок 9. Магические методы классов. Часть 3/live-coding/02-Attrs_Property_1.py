# ВАРИАНТ 1 — ИСПОЛЬЗУЕМ @property (точечный контроль каждого поля)
# ---------------------------------------------------------------
# Где уместно: когда полей немного, и для каждого хочется явно
# описать логику чтения/записи/запрета удаления.

class UserProp:
    def __init__(self, name, age, email):
        # Храним реальные значения в "приватных" атрибутах
        self._name = None
        self._age = None
        self._email = None

        # Используем сеттеры, чтобы применить валидацию уже в __init__
        self.name = name
        self.age = age
        self.email = email

    # ---- name ----
    @property
    def name(self):
        """Имя с авто-капитализацией"""
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("name: непустая строка")
        self._name = value.strip().title()

    @name.deleter
    def name(self):
        raise AttributeError("Нельзя удалять name")

    # ---- age ----
    @property
    def age(self):
        """Возраст: целое число >= 0"""
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("age: целое число >= 0")
        self._age = value

    @age.deleter
    def age(self):
        raise AttributeError("Нельзя удалять age")

    # ---- email ----
    @property
    def email(self):
        """Email: приведение к нижнему регистру и минимальная проверка"""
        return self._email

    @email.setter
    def email(self, value):
        if not isinstance(value, str) or "@" not in value or value.count("@") != 1:
            raise ValueError("email: строка с одним '@'")
        self._email = value.strip().lower()

    @email.deleter
    def email(self):
        raise AttributeError("Нельзя удалять email")

    # ---- виртуальное (read-only) свойство ----
    @property
    def display(self):
        """Красивое отображение"""
        return f"{self.name} <{self.email}>"

    def __repr__(self):
        return f"UserProp(name={self.name!r}, age={self.age!r}, email={self.email!r})"


u = UserProp("aLiCe", 30, "Alice@Example.COM")
print(u.display)                  # Alice <alice@example.com>
u.age = 31                        # ok
try:
    del u.email                   # запрещено
except AttributeError as e:
    print("OK:", e)
print(u)                          # __repr__
