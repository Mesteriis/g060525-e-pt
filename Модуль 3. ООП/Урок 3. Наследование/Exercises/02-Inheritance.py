# Иерархия классов: Электронные устройства.
#
# Постройте иерархию из трёх уровней:
# Device → Computer → Laptop / Desktop
#
# Используйте методы базового класса в дочерних, примените super().
#
# Шаги:
# 1. Создайте базовый класс Device с атрибутами name и power (в ваттах).
#    Добавьте метод info(), который выводит название устройства и мощность.
#
# 2. Создайте класс Computer, наследующий от Device.
#    Добавьте атрибут os (операционная система) и переопределите метод info(),
#    дополняя его выводом информации об ОС.
#
# 3. Создайте два подкласса:
#    - Laptop: добавьте атрибут battery_life (в часах)
#    - Desktop: добавьте атрибут form_factor (например, "mini tower", "full tower")
#
# 4. В каждом подклассе переопределите метод info(),
#    вызывая super().info() и добавляя собственные поля.
#
# 5. В функции main() создайте по одному объекту каждого класса и вызовите метод info().

# Базовый класс Device
class Device:
    def __init__(self, name, power):
        # Название устройства и мощность (в ваттах)
        self.name = name
        self.power = power

    def info(self):
        # Базовая информация об устройстве
        print(f"Устройство: {self.name}")
        print(f"Потребляемая мощность: {self.power} Вт")


# Класс Computer — наследует от Device
class Computer(Device):
    def __init__(self, name, power, os):
        # Вызываем конструктор родителя
        super().__init__(name, power)
        self.os = os  # Операционная система

    def info(self):
        # Сначала вызываем базовый метод info() из Device
        super().info()
        # Дополняем информацией о системе
        print(f"Операционная система: {self.os}")


# Подкласс Laptop — наследует от Computer
class Laptop(Computer):
    def __init__(self, name, power, os, battery_life):
        # Вызываем конструктор родителя Computer
        super().__init__(name, power, os)
        self.battery_life = battery_life  # Время работы от батареи в часах

    def info(self):
        # Вызываем метод info() из Computer
        super().info()
        # Добавляем информацию о батарее
        print(f"Время работы от батареи: {self.battery_life} ч")


# Подкласс Desktop — наследует от Computer
class Desktop(Computer):
    def __init__(self, name, power, os, form_factor):
        # Вызываем конструктор родителя Computer
        super().__init__(name, power, os)
        self.form_factor = form_factor  # Форм-фактор корпуса

    def info(self):
        # Вызываем метод info() из Computer
        super().info()
        # Добавляем информацию о корпусе
        print(f"Форм-фактор: {self.form_factor}")


# Основная функция
def main():
    # Создаём ноутбук
    laptop = Laptop("MacBook Air", 45, "macOS", 12)
    print("=== Информация о ноутбуке ===")
    laptop.info()

    print()  # Пустая строка между выводами

    # Создаём настольный ПК
    desktop = Desktop("Gaming PC", 650, "Windows 11", "full tower")
    print("=== Информация о настольном ПК ===")
    desktop.info()


if __name__ == "__main__":
    main()
