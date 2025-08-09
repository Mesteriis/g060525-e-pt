# === Зачем нужен @property? ===
#
# В Python мы можем использовать геттеры и сеттеры через методы `get_model()`, `set_model()`.
# Но это делает обращение к атрибуту неудобным:
#
#     car.set_model("Toyota")
#     print(car.get_model())
#
# С помощью декоратора @property мы можем оставить *тот же контроль* за доступом,
# но обращаться к атрибуту как будто напрямую:
#
#     car.model = "Toyota"
#     print(car.model)
#
# Это повышает читаемость, облегчает миграцию и делает API более «питоничным».

class Car:
    def __init__(self, model, year):
        self.__model = None
        self.__year = None
        self.model = model  # используем property
        self.year = year    # используем property

    @property
    def model(self):
        """Геттер для model"""
        return self.__model[0]

    @model.setter
    def model(self, value):
        """Сеттер с валидацией"""
        if isinstance(value, str):
            self.__model = value
        else:
            raise ValueError("Model must be a string")

    @property
    def year(self):
        """Геттер для year"""
        return self.__year

    @year.setter
    def year(self, value):
        """Сеттер с валидацией"""
        if value > 1885:
            self.__year = value
        else:
            raise ValueError("Year must be greater than 1885")


def main():
    car = Car("Toyota", 2020)
    print("Модель:", car.model)   # Вызывается геттер
    car.year = 2021               # Вызывается сеттер
    print("Год выпуска:", car.year)


if __name__ == "__main__":
    main()
