# Класс Locker — ящик с замком
# Демонстрация __getattribute__, __setattr__, __delattr__, __getattr__.
#
# Идея:
# - Доступ к содержимому только если замок открыт.
# - Нельзя удалить замок.
# - Если запрашиваем несуществующее свойство — возвращаем "Нет данных".
#
# Пояснения:
# __getattribute__ — перехватывает любое обращение к атрибуту.
# __setattr__ — перехватывает любое присвоение.
# __delattr__ — перехватывает удаление атрибута.
# __getattr__ — вызывается, если атрибут не найден.

class Locker:
    def __init__(self):
        pass

    def __getattribute__(self, name):
        pass

    def __setattr__(self, name, value):
        pass

    def __delattr__(self, name):
        pass

    def __getattr__(self, name):
        pass


# Пример работы
locker = Locker()

try:
    print(locker.content)  # Попытка прочитать при закрытом замке
except PermissionError as e:
    print("Ошибка:", e)

locker.is_locked = False  # Открываем замок
print("Содержимое:", locker.content)

print("Цвет:", locker.color)  # Атрибута нет — вернётся "Нет данных"

try:
    del locker.is_locked
except AttributeError as e:
    print("Ошибка:", e)
