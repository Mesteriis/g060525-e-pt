# Задание: Использование @property в классе Product
# Описание:
#
# Создайте класс Product для представления товара.
# Реализуйте свойства name и price с помощью декораторов @property.
# Добавьте валидацию при установке значений.
#
# Требования:
#
# Приватные атрибуты: _name и _price.
# Свойство name:
#     - getter возвращает значение _name.
#     - setter проверяет, что имя — непустая строка.
# Свойство price:
#     - getter возвращает значение _price.
#     - setter проверяет, что цена положительная (больше 0).

class Product(object):
    def __init__(self, name, price):
        self.__name = name
        self.__price = price

    def __str__(self):
        return f"Название: {self.__name},  Цена: {self.__price}"

    @property
    def name(self):
        return self.__name
    @property
    def price(self):
        return self.__price

    @name.setter
    def name(self, name):
        if isinstance(name, str):
            self.__name = name
        else:
            raise TypeError("name must be a string")

    @price.setter
    def price(self, price):
        if (isinstance(price, int) or isinstance(price, float)) and (price > 0):
            self.__price = price
        else:
            raise TypeError("price must be a number or float and be mach more by zero bleat")


goods = Product("Подтяжки для носков P&G", 9.99)
print(goods)
goods.price = "sale"
print(goods)
goods.name = 1
print(goods)