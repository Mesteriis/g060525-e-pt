# Задание: Абстрактный класс Transport и расчёт времени в пути
# Описание:
#
# Создайте абстрактный класс Transport с абстрактным методом travel_time(distance),
# который должен возвращать время в пути (в часах) при заданном расстоянии.
#
# Реализуйте два подкласса: Car и Bicycle.
# У каждого подкласса должна быть своя скорость и реализация метода travel_time.
#
# Требования:
#
# Абстрактный класс Transport (используйте модуль abc).
# Метод travel_time(distance) помечен как @abstractmethod.
# Класс Car имеет фиксированную скорость (например, 100 км/ч).
# Класс Bicycle имеет фиксированную скорость (например, 20 км/ч).
# Метод travel_time должен принимать расстояние (в км) и возвращать количество часов.
# Напишите функцию print_travel_times(transport_list, distance), которая вызывает travel_time для каждого объекта.

from abc import ABC, abstractmethod

# --- Абстрактный класс Transport ---
class Transport(ABC):
    """
    Абстрактный класс, представляющий транспортное средство.
    Определяет обязательный метод travel_time().
    """

    @abstractmethod
    def travel_time(self, distance):
        """
        Абстрактный метод: принимает расстояние (в км) и возвращает время в пути (в часах).
        """
        pass


# --- Класс Car ---
class Car(Transport):
    def __init__(self):
        self.speed = 100  # км/ч

    def travel_time(self, distance):
        """
        Возвращает время в пути на машине: расстояние / скорость
        """
        return distance / self.speed


# --- Класс Bicycle ---
class Bicycle(Transport):
    def __init__(self):
        self.speed = 20  # км/ч

    def travel_time(self, distance):
        """
        Возвращает время в пути на велосипеде: расстояние / скорость
        """
        return distance / self.speed


# --- Функция для вывода времени в пути ---
def print_travel_times(transport_list, distance):
    """
    Принимает список транспортных средств и расстояние,
    выводит время в пути для каждого объекта.
    """
    for transport in transport_list:
        time = transport.travel_time(distance)
        print(f"{transport.__class__.__name__}: {time:.2f} часов")


# --- Пример использования ---
def main():
    distance = 200  # расстояние в километрах

    car = Car()
    bike = Bicycle()

    transports = [car, bike]
    print_travel_times(transports, distance)


if __name__ == "__main__":
    main()
