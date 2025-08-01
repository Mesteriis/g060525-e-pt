# Иерархия классов: Животные.
#
# Постройте иерархию из 4 уровней:
# Animal → Mammal → Carnivore/Herbivore → Tiger, Cow
#
# Продемонстрируйте наследование, метод info() и вызов super().
#
# Шаги:
# 1. Создайте базовый класс Animal с атрибутом name и методом info(), который выводит имя.
#
# 2. Создайте класс Mammal (наследник Animal).
#    Добавьте атрибут temperature (постоянная температура тела) и переопределите метод info().
#
# 3. Создайте два подкласса Mammal:
#    - Carnivore (плотоядное): добавьте атрибут favorite_prey
#    - Herbivore (травоядное): добавьте атрибут favorite_plant
#
# 4. Создайте конкретных животных:
#    - Tiger — наследник Carnivore, с фиксированными значениями prey и name
#    - Cow — наследник Herbivore, с фиксированной травой и именем
#
# 5. В каждом классе переопределите метод info(), вызывая super().info() и добавляя свои детали.
# 6. В функции main() создайте объекты Tiger и Cow и вызовите метод info().


# Базовый класс Animal
class Animal:
    def __init__(self, name):
        self.name = name

    def info(self):
        print(f"Я животное по имени {self.name}")


# Класс Mammal — наследник Animal
class Mammal(Animal):
    def __init__(self, name, temperature):
        # Вызываем конструктор родителя (Animal)
        super().__init__(name)
        self.temperature = temperature

    def info(self):
        # Выводим имя животного (из Animal)
        super().info()
        # Добавляем информацию о температуре тела
        print(f"Я млекопитающее. Температура тела: {self.temperature}°C")


# Класс Carnivore — наследник Mammal (плотоядное)
class Carnivore(Mammal):
    def __init__(self, name, temperature, favorite_prey):
        # Вызываем конструктор Mammal
        super().__init__(name, temperature)
        self.favorite_prey = favorite_prey

    def info(self):
        # Показываем базовую информацию из Mammal
        super().info()
        # Добавляем, чем питается хищник
        print(f"Я хищник. Любимая добыча: {self.favorite_prey}")


# Класс Herbivore — наследник Mammal (травоядное)
class Herbivore(Mammal):
    def __init__(self, name, temperature, favorite_plant):
        # Вызываем конструктор Mammal
        super().__init__(name, temperature)
        self.favorite_plant = favorite_plant

    def info(self):
        # Показываем базовую информацию из Mammal
        super().info()
        # Добавляем, чем питается травоядное
        print(f"Я травоядное. Любимое растение: {self.favorite_plant}")


# Конкретный хищник — Тигр
class Tiger(Carnivore):
    def __init__(self):
        # Задаём фиксированные значения
        super().__init__(name="Тигр", temperature=37.5, favorite_prey="олени")

    def info(self):
        print("=== Информация о тигре ===")
        super().info()


# Конкретное травоядное — Корова
class Cow(Herbivore):
    def __init__(self):
        # Задаём фиксированные значения
        super().__init__(name="Корова", temperature=38.5, favorite_plant="трава")

    def info(self):
        print("=== Информация о корове ===")
        super().info()


# Основная функция
def main():
    t = Tiger()
    t.info()

    print()

    c = Cow()
    c.info()


if __name__ == "__main__":
    main()
