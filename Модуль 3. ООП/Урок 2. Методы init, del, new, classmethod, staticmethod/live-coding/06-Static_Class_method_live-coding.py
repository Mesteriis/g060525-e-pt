class Temperature:
    def __init__(self, celsius):
        """
        Основной конструктор. Температура в градусах Цельсия.
        """
        self.celsius = celsius
        print(f"Температура установлена: {self.celsius}°C")

    @classmethod
    def from_fahrenheit(cls, fahrenheit):
        """
        Альтернативный конструктор. Принимает температуру в Фаренгейтах.
        """
        c = (fahrenheit - 32) * 5 / 9
        print(f"Преобразование {fahrenheit}°F в {c:.2f}°C")
        return cls(c)


def main():
    t1 = Temperature(25)             # напрямую в °C
    t2 = Temperature.from_fahrenheit(98)  # через classmethod

    print(t1)
    print(t2)

if __name__ == "__main__":
    main()
