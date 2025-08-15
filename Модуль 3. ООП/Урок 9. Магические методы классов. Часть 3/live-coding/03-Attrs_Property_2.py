# ВАРИАНТ 2 — МАГИЧЕСКИЕ МЕТОДЫ (централизованный перехват атрибутов)
# -------------------------------------------------------------------
# Где уместно: когда полей много/динамичны, хочется единую точку
# управления чтением/записью/удалением. Это «глобальная» замена property.
#
# ВНИМАНИЕ: аккуратно используем object.__getattribute__/__setattr__/__delattr__
# чтобы избежать рекурсии.

class UserMagic:
    _MANAGED = {"name", "age", "email"}  # поля, которыми управляем «магически»

    def __init__(self, name, age, email):
        # Внутреннее хранилище данных (чтоб не путаться с «публичными» именами)
        object.__setattr__(self, "_data", {})
        # Инициализация через обычные присваивания — уйдут в __setattr__ с валидацией
        self.name = name
        self.age = age
        self.email = email

    # ---- чтение атрибута ----
    def __getattribute__(self, name):
        # Логика: если обращаются к управляемому полю — читаем из _data,
        # иначе — стандартное поведение.
        if name in object.__getattribute__(self, "_MANAGED"):
            data = object.__getattribute__(self, "_data")
            return data.get(name, None)  # если не установлено — None
        if name == "display":
            # «Виртуальное» read-only свойство без @property
            data = object.__getattribute__(self, "_data")
            nm = data.get("name")
            em = data.get("email")
            return f"{nm} <{em}>" if nm and em else None
        # всё прочее — по умолчанию
        return object.__getattribute__(self, name)

    # ---- запись атрибута ----
    def __setattr__(self, name, value):
        if name in self._MANAGED:
            # централизованная валидация
            if name == "name":
                if not isinstance(value, str) or not value.strip():
                    raise ValueError("name: непустая строка")
                value = value.strip().title()
            elif name == "age":
                if not isinstance(value, int) or value < 0:
                    raise ValueError("age: целое число >= 0")
            elif name == "email":
                if not isinstance(value, str) or "@" not in value or value.count("@") != 1:
                    raise ValueError("email: строка с одним '@'")
                value = value.strip().lower()
            # сохраняем в _data
            self._data[name] = value
        else:
            # для служебных и любых иных атрибутов — стандартная установка
            object.__setattr__(self, name, value)

    # ---- удаление атрибута ----
    def __delattr__(self, name):
        if name in self._MANAGED or name == "display":
            raise AttributeError(f"Нельзя удалять {name}")
        object.__delattr__(self, name)

    # Если атрибут не найден обычным путём — можно вернуть дефолт
    def __getattr__(self, name):
        # вызывется ТОЛЬКО если __getattribute__ не нашёл атрибут
        return None

    def __repr__(self):
        d = object.__getattribute__(self, "_data")
        return f"UserMagic(name={d.get('name')!r}, age={d.get('age')!r}, email={d.get('email')!r})"


u = UserMagic("bOb", 25, "Bob@Mail.Org")
print(u.display)                  # Bob <bob@mail.org>
u.age = 26                        # ок, прошли централизованную валидацию
print(u.name, u.age, u.email)
try:
    del u.name                    # запрещено
except AttributeError as e:
    print("OK:", e)
print(u)
