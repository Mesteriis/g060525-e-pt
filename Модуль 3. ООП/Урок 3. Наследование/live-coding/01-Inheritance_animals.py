# Базовый класс Animal
class Animal:
    def __init__(self, name, age, weight):
        # Атрибут name будет у каждого животного
        self.name = name
        self.age = age
        self.weight = weight
        print(f"Создано животное: {self.name}")

    def speak(self):
        # Метод speak() определён в базовом классе
        # Его можно переопределить в подклассах
        print(f"{self.name} издаёт неопределённый звук")


# Подкласс Dog наследует Animal
class Dog(Animal):
    def __init__(self, name, age, weight, breed):
        # Вызываем конструктор родителя, чтобы инициализировать name
        super().__init__(name, age, weight)  # то же самое, что и self.name = name; self.age = age; self.weight = weight
        # Добавляем новый атрибут, специфичный для собаки
        self.breed = breed
        print(f"Это собака породы: {self.breed}")

    def speak(self):
        # Переопределяем метод speak для собаки
        print(f"{self.name} говорит: Гав-гав!")


# Подкласс Cat наследует Animal
class Cat(Animal):
    def __init__(self, name, age, weight, color, tail_length):
        # Вызываем конструктор родителя для name
        super().__init__(name, age, weight)
        # Добавляем атрибут цвета, уникальный для кошки
        self.color = color
        self.tail_length = tail_length
        print(f"Это кошка цвета: {self.color}")

    def speak(self):
        # Переопределяем метод speak для кошки
        print(f"{self.name} говорит: Мяу!")


# Подкласс Bird наследует Animal
class Bird(Animal):
    # Здесь мы не переопределяем __init__, используем родительский
    def speak(self):
        # Переопределяем только метод speak
        print(f"{self.name} чирикает: Чирик-чирик!")


# Основная программа
if __name__ == "__main__":
    # Создаём объект класса Dog
    d = Dog("Бобик", 18, 30, "овчарка")  # Вызовется __init__ из Dog и из Animal
    d.speak()  # Вызовется переопределённый speak из Dog

    # Создаём объект класса Cat
    c = Cat("Мурка", 1, 20, "чёрная", 100)  # Вызовется __init__ из Cat и из Animal
    c.speak()  # Вызовется переопределённый speak из Cat

    # Создаём объект класса Bird
    b = Bird("Чижик", 650000000, 5000)  # Используется __init__ из родителя Animal
    b.speak()  # Вызовется speak из Bird
