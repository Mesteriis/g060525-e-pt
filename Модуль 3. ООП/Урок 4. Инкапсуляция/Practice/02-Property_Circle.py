# Задание: Свойство только для чтения с @property в классе Circle
# Описание:
#
# Создайте класс Circle с защищёным атрибутом радиуса.
# Добавьте свойства для доступа к радиусу и вычисления площади.
#
# Требования:
#
# Защищённый атрибут: __radius.
# Свойство radius:
#     - getter возвращает значение __radius.
#     - setter проверяет, что радиус положительный.
# Свойство area:
#     - только для чтения (только getter).
#     - возвращает площадь круга: π * r² (используйте 3.14).

from math import pi

class Circle:

    def __init__(self, radius):
        self.__radius = radius

    @property
    def area(self):
        return pi * (self.__radius ** 2)

    @property
    def radius(self):
        return self.__radius

    @radius.setter
    def radius(self, value):
        if value <= 0:
            raise ValueError("Радиус должен быть больше нуля...")
        else:
            self.__radius = value

# Пример использования
def main():
    c = Circle(5)
    print("Радиус:", c.radius)      # Вызывается геттер
    print("Площадь:", c.area)       # Только геттер, setter отсутствует

    # Изменим радиус
    c.radius = 10
    print("Новый радиус:", c.radius)
    print("Новая площадь:", c.area)

    # Попробуем установить некорректное значение
    try:
        c.radius = -3
    except ValueError as e:
        print("Ошибка:", e)

    # Попробуем изменить площадь (невозможно — setter не определён)
    try:
        c.area = 100  # Ошибка: свойство только для чтения
    except AttributeError as e:
        print("Ошибка при изменении площади:", e)

    # c.area = 100
    c._Circle__area = 10


if __name__ == "__main__":
    main()
