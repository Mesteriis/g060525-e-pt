class SmartWarehouse:
    def __init__(self, location):
        # Обычное присвоение — сработает __setattr__, но не заблокирует
        self.location = location
        self.items = {"яблоки": 100, "бананы": 50}

    def __getattribute__(self, name):
        print(f"[LOG] Запрос атрибута: {name}")
        return object.__getattribute__(self, name)

    def __setattr__(self, name, value):
        print(f"[LOG] Изменение {name} → {value!r}")
        if name == "location" and name in self.__dict__:
            raise AttributeError("Нельзя менять местоположение склада!")
        object.__setattr__(self, name, value)

    def __delattr__(self, name):
        print(f"[LOG] Удаление атрибута: {name}")
        if name == "items":
            raise AttributeError("Нельзя удалить список товаров!")
        object.__delattr__(self, name)

    def __getattr__(self, name):
        # Срабатывает только если атрибут не найден обычным способом
        print(f"[LOG] Атрибут {name!r} не найден, возвращаю None.")
        return None

    # Бизнес-методы
    def get_item_count(self, item):
        return self.items.get(item, 0)

    def add_item(self, item, amount):
        self.items[item] = self.items.get(item, 0) + amount

    def remove_item(self, item, amount):
        if self.items.get(item, 0) < amount:
            raise ValueError("Недостаточно товара на складе!")
        self.items[item] -= amount


# Пример работы
warehouse = SmartWarehouse("Мюнхен")
print("Локация:", warehouse.location)

warehouse.add_item("груши", 30)
print("Груш:", warehouse.get_item_count("груши"))

try:
    warehouse.location = "Гамбург"
except AttributeError as e:
    print("Ошибка:", e)

print("Температура:", warehouse.temperature)  # None

try:
    del warehouse.items
except AttributeError as e:
    print("Ошибка:", e)
