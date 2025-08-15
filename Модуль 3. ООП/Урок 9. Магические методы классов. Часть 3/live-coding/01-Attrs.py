# __getattr__(self, name)
#   - Вызывается, когда атрибут НЕ найден обычным способом (в __dict__, у класса, через __getattribute__).
#   - Часто используют для возврата значения по умолчанию или динамического создания атрибутов.
#
# __getattribute__(self, name)
#   - Вызывается ПРИ ЛЮБОМ обращении к атрибуту (даже если он есть).
#   - Опасен тем, что легко уйти в бесконечную рекурсию, если обращаться к self.attr напрямую.
#     Чтобы безопасно получить атрибут, используйте object.__getattribute__(self, name).
#   - Обычно применяют для логирования, контроля доступа, перехвата всех обращений.
#
# __setattr__(self, name, value)
#   - Вызывается при ЛЮБОЙ установке атрибута (self.x = value).
#   - Чтобы реально записать значение, нужно вызвать object.__setattr__(self, name, value),
#     иначе зациклитесь.
#   - Используют для валидации данных, логирования, автоматических преобразований.
#
# __delattr__(self, name)
#   - Вызывается при удалении атрибута (del self.x).
#   - Чтобы реально удалить, нужно вызвать object.__delattr__(self, name).
#   - Применяют для контроля, логирования или запрета удаления атрибутов.

class Demo:
    def __init__(self):
        self.existing = 42

    def __getattr__(self, name):
        # Вызывается только если атрибут не найден
        print(f"[__getattr__] Атрибут '{name}' не найден, возвращаю None")
        return None

    def __getattribute__(self, name):
        # Вызывается всегда
        print(f"[__getattribute__] Обращение к '{name}'")
        return object.__getattribute__(self, name)

    def __setattr__(self, name, value):
        print(f"[__setattr__] Устанавливаю '{name}' = {value}")
        object.__setattr__(self, name, value)

    def __delattr__(self, name):
        print(f"[__delattr__] Удаляю '{name}'")
        object.__delattr__(self, name)


# ===== Пример =====
obj = Demo()

print(obj.existing)       # __getattribute__ → найден
print(obj.missing)        # __getattribute__ → нет → __getattr__

obj.new_attr = 100        # __setattr__
print(obj.new_attr)       # __getattribute__

del obj.new_attr          # __delattr__
print(obj.new_attr)       # __getattribute__ → нет → __getattr__
