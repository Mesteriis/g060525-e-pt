# Описание:
# Смоделируйте работу корзины интернет-магазина.
#
# Требования:
# 1. Инкапсуляция — приватный список товаров __items (каждый товар — кортеж (название, цена)).
# 2. Конструктор — создаёт пустую корзину или с заранее заданным списком товаров.
# 3. Методы:
#    - add_item(name, price) — добавить товар.
#    - remove_item(name) — удалить товар по имени.
#    - total() — вернуть сумму всех товаров.
# 4. Геттеры/сеттеры:
#    - get_items() — вернуть копию списка товаров.
#    - set_items(new_items) — заменить список товаров (только список кортежей (str, float)).
# 5. Магические методы:
#    - __add__ — объединение двух корзин.
#    - __len__ — количество товаров.
#    - __eq__, __lt__, __gt__ — сравнение по сумме (total()).
#    - __str__ и __repr__ — красивый вывод.

class ShoppingCart:
    """
    Класс ShoppingCart моделирует корзину интернет-магазина.
    Поддерживает инкапсуляцию, геттеры/сеттеры и магические методы.
    """

    def __init__(self, items=None):
        """
        Конструктор.
        :param items: Список кортежей (название: str, цена: float)
        """
        if items is None:
            self.__items = []
        else:
            # Проверяем, что входные данные корректны
            if all(isinstance(name, str) and isinstance(price, (int, float)) for name, price in items):
                self.__items = list(items)  # Делаем копию
            else:
                raise ValueError("Все товары должны быть в формате (str, float)")

    # ------------------ Методы работы с корзиной ------------------

    def add_item(self, name: str, price: float):
        """Добавляет товар в корзину."""
        if not isinstance(name, str) or not isinstance(price, (int, float)):
            raise TypeError("Название должно быть str, цена — число")
        self.__items.append((name, price))

    def remove_item(self, name: str):
        """Удаляет товар по имени (первое совпадение)."""
        for item in self.__items:
            if item[0] == name:
                self.__items.remove(item)
                return
        raise ValueError(f"Товар '{name}' не найден")

    def total(self) -> float:
        """Возвращает общую сумму корзины."""
        return sum(price for _, price in self.__items)

    # ------------------ Геттеры и сеттеры ------------------

    def get_items(self):
        """Возвращает копию списка товаров."""
        return self.__items.copy()

    def set_items(self, new_items):
        """Заменяет весь список товаров (только если формат верный)."""
        if all(isinstance(name, str) and isinstance(price, (int, float)) for name, price in new_items):
            self.__items = list(new_items)
        else:
            raise ValueError("Все товары должны быть в формате (str, float)")

    # ------------------ Магические методы ------------------

    def __add__(self, other):
        """Объединяет две корзины в новую."""
        if isinstance(other, ShoppingCart):
            return ShoppingCart(self.__items + other.__items)
        return NotImplemented

    def __len__(self):
        """Количество товаров в корзине."""
        return len(self.__items)

    def __eq__(self, other):
        """Сравнение корзин по общей сумме."""
        if isinstance(other, ShoppingCart):
            return self.total() == other.total()
        return NotImplemented

    def __lt__(self, other):
        """Меньше по общей сумме."""
        if isinstance(other, ShoppingCart):
            return self.total() < other.total()
        return NotImplemented

    def __gt__(self, other):
        """Больше по общей сумме."""
        if isinstance(other, ShoppingCart):
            return self.total() > other.total()
        return NotImplemented

    def __str__(self):
        """Красивый вывод для пользователя."""
        items_str = ", ".join([f"{name} ({price:.2f}₽)" for name, price in self.__items])
        return f"Корзина: {items_str if items_str else 'пусто'} | Итого: {self.total():.2f}₽"

    def __repr__(self):
        """Техническое представление объекта."""
        return f"ShoppingCart(items={self.__items!r})"


# ------------------ Пример использования ------------------
if __name__ == "__main__":
    cart1 = ShoppingCart()
    cart1.add_item("Яблоки", 150)
    cart1.add_item("Хлеб", 50)

    cart2 = ShoppingCart([("Молоко", 80), ("Сыр", 200)])

    print(cart1)  # Корзина: Яблоки (150.00₽), Хлеб (50.00₽) | Итого: 200.00₽
    print(cart2)  # Корзина: Молоко (80.00₽), Сыр (200.00₽) | Итого: 280.00₽

    # Объединение корзин
    cart3 = cart1 + cart2
    print(cart3)  # Корзина: Яблоки (150.00₽), Хлеб (50.00₽), Молоко (80.00₽), Сыр (200.00₽) | Итого: 480.00₽

    # Сравнение корзин
    print(cart1 < cart2)  # True
    print(cart1 == cart2)  # False
    print(len(cart3))  # 4
