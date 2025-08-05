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


class Circle:
    def __init__(self, radius):
        # Используем сеттер для установки с проверкой
        self.radius = radius

    # --- Свойство radius ---
    @property
    def radius(self):
        """
        Геттер для радиуса.
        """
        return self.__radius

    @radius.setter
    def radius(self, value):
        """
        Сеттер с валидацией: радиус должен быть положительным числом.
        """
        if isinstance(value, (int, float)) and value > 0:
            self.__radius = value
        else:
            raise ValueError("Радиус должен быть положительным числом")

    # --- Свойство area (только для чтения) ---
    @property
    def area(self):
        """
        Только геттер: возвращает площадь круга.
        Формула: π * r² (используется 3.14).
        """
        return 3.14 * self.__radius ** 2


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


if __name__ == "__main__":
    main()
