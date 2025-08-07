# Задание: Абстрактный класс Sensor и измерения
# Описание:
#
# Смоделируйте работу датчиков. У каждого датчика должен быть метод measure(),
# возвращающий значение измерения (например, температура или влажность).
#
# Требования:
#
# Абстрактный класс Sensor с методом measure().
# Два подкласса:
#   - TemperatureSensor возвращает "Температура: 22°C"
#   - HumiditySensor возвращает "Влажность: 55%"
# Напишите функцию read_all_sensors(sensors), вызывающую measure() у каждого датчика.

from abc import ABC, abstractmethod

# Абстрактный базовый класс Sensor
class Sensor(ABC):
    @abstractmethod
    def measure(self):
        """
        Абстрактный метод для получения показаний датчика.
        Должен быть реализован в подклассах.
        """
        pass


# Подкласс TemperatureSensor — датчик температуры
class TemperatureSensor(Sensor):
    def measure(self):
        # Возвращает строку с текущей температурой
        return "Температура: 22°C"


# Подкласс HumiditySensor — датчик влажности
class HumiditySensor(Sensor):
    def measure(self):
        # Возвращает строку с текущей влажностью
        return "Влажность: 55%"


# Функция, принимающая список датчиков и вызывающая у каждого метод measure
def read_all_sensors(sensors):
    """
    Принимает список объектов, реализующих интерфейс Sensor,
    и выводит результат работы метода measure() для каждого.
    """
    for sensor in sensors:
        print(sensor.measure())


# Демонстрация работы
def main():
    # Создаём экземпляры конкретных датчиков
    temp_sensor = TemperatureSensor()
    hum_sensor = HumiditySensor()

    # Объединяем их в список
    all_sensors = [temp_sensor, hum_sensor]

    # Выводим данные со всех датчиков
    read_all_sensors(all_sensors)

if __name__ == "__main__":
    main()
