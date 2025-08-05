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


class Product:
    def __init__(self, name, price):
        # Используем свойства для установки значений — это сразу включает валидацию
        self.name = name
        self.price = price

    # --- Свойство name ---
    @property
    def name(self):
        """
        Геттер для имени товара
        """
        return self._name

    @name.setter
    def name(self, value):
        """
        Сеттер с валидацией: имя должно быть непустой строкой
        """
        if isinstance(value, str) and value.strip():
            self._name = value.strip()
        else:
            raise ValueError("Имя должно быть непустой строкой")

    # --- Свойство price ---
    @property
    def price(self):
        """
        Геттер для цены
        """
        return self._price

    @price.setter
    def price(self, value):
        """
        Сеттер с валидацией: цена должна быть положительным числом
        """
        if isinstance(value, (int, float)) and value > 0:
            self._price = value
        else:
            raise ValueError("Цена должна быть положительным числом")



# Пример использования
def main():
    p = Product("Ноутбук", 75000)
    print(f"Товар: {p.name}, цена: {p.price} руб.")

    # Изменим имя и цену
    p.name = "Игровой ноутбук"
    p.price = 89999
    print(f"Обновлено: {p.name}, цена: {p.price} руб.")

    # Попробуем установить некорректную цену
    try:
        p.price = -100
    except ValueError as e:
        print("Ошибка:", e)

    # Попробуем установить пустое имя
    try:
        p.name = ""
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
