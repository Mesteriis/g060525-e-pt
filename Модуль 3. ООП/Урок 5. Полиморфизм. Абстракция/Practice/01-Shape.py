# Задание: Абстрактный класс Shape
# Описание:
#
# Создайте абстрактный класс Shape, представляющий геометрическую фигуру.
# Определите в нём абстрактный метод area(), который должен возвращать площадь.
# Реализуйте два подкласса: Circle и Rectangle, каждый со своей реализацией метода area().
#
# Требования:
#
# Класс Shape должен быть абстрактным (используйте модуль abc).
# В классе Shape должен быть метод area(), помеченный как @abstractmethod.
# Класс Circle должен принимать радиус и возвращать площадь круга (π * r²).
# Класс Rectangle должен принимать ширину и высоту и возвращать их произведение.
# Напишите функцию print_area(shape), которая принимает объект Shape и печатает его площадь.


from abc import ABC, abstractmethod

# --- Абстрактный класс Shape ---
class Shape(ABC):
    """
    Абстрактный базовый класс для геометрических фигур.
    Определяет интерфейс для вычисления площади.
    """

    @abstractmethod
    def area(self):
        """
        Метод, который должен быть реализован в каждом потомке.
        Возвращает площадь фигуры.
        """
        pass


# --- Подкласс Circle ---
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        # Формула площади круга: π * r^2 (используем приближённое значение π = 3.14)
        return 3.14 * self.radius ** 2


# --- Подкласс Rectangle ---
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        # Формула площади прямоугольника: ширина * высота
        return self.width * self.height


# --- Полиморфная функция ---
def print_area(shape: Shape):
    """
    Принимает объект типа Shape и печатает его площадь.
    Благодаря полиморфизму работает с любым подклассом Shape.
    """
    print(f"Площадь фигуры: {shape.area()}")


# --- Пример использования ---
def main():
    circle = Circle(5)
    rectangle = Rectangle(4, 6)

    print_area(circle)     # Площадь круга
    print_area(rectangle)  # Площадь прямоугольника

    # ❌ Попытка создать Shape напрямую приведёт к ошибке:
    # shape = Shape()  # TypeError: Can't instantiate abstract class

if __name__ == "__main__":
    main()
