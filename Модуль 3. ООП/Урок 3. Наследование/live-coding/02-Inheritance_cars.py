# Базовый класс Vehicle (транспортное средство)
class Vehicle:
    # Атрибут класса (общий для всех экземпляров)
    vehicle_count = 0

    def __init__(self, brand):
        # Инициализируем марку транспорта (например, Toyota, BMW и т.д.)
        self.brand = brand

        # При каждом создании объекта увеличиваем общий счётчик
        Vehicle.vehicle_count += 1

        print(f"Создано транспортное средство: {self.brand}")

    @classmethod
    def get_total(cls):
        """
        Метод класса, вызывается от класса, а не от объекта.
        Используется для получения общего количества созданных транспортов.
        """
        print(f"Всего транспортных средств: {cls.vehicle_count}")


# Подкласс Car (автомобиль) наследует от Vehicle
class Car(Vehicle):
    def __init__(self, brand, model):
        # Вызываем родительский __init__, чтобы установить brand и увеличить счётчик
        super().__init__(brand)
        # Добавляем собственный атрибут — модель автомобиля
        self.model = model

        print(f"Автомобиль: {self.brand} {self.model}")


# Подкласс Bike (велосипед) наследует от Vehicle
class Bike(Vehicle):
    def __init__(self, brand, speed):
        # Вызываем родительский __init__, чтобы установить brand и увеличить счётчик
        super().__init__(brand)
        # Добавляем атрибут — максимальная скорость велосипеда
        self.speed = speed

        print(f"Велосипед: {self.brand}, макс. скорость: {self.speed} км/ч")


# Подкласс Truck (грузовик) наследует от Vehicle
class Truck(Vehicle):
    def __init__(self, brand, capacity):
        # Вызываем родительский __init__, чтобы установить brand и увеличить счётчик
        super().__init__(brand)
        # Добавляем атрибут — грузоподъёмность в тоннах
        self.capacity = capacity

        print(f"Грузовик: {self.brand}, грузоподъёмность: {self.capacity} тонн")


# Основной блок программы
if __name__ == "__main__":
    # Создаём автомобиль
    car = Car("Toyota", "Corolla")  # Вызовется __init__ из Car и из Vehicle
    car2 = Car("Porsche", "936")

    # Создаём велосипед
    bike = Bike("BMX", 40)  # Вызовется __init__ из Bike и из Vehicle

    # Создаём грузовик
    truck = Truck("Volvo", 20)  # Вызовется __init__ из Truck и из Vehicle
    truck2 = Truck("MAN", 40)

    # Выводим общее количество транспортных средств
    Vehicle.get_total()  # Вызываем метод класса от самого класса