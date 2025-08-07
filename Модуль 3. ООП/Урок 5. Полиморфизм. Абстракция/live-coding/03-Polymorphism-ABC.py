# === Зачем нужны полиморфизм и абстракция ===
#
# 🔹 Абстракция — позволяет нам описывать **общее поведение**, не вдаваясь в детали реализации.
# Вместо того чтобы писать конкретные классы вроде "Собака, Кот", мы создаём "Животное",
# которое умеет "говорить" — а как именно, решает подкласс.
#
# 🔹 Полиморфизм — позволяет использовать объекты **разных классов одинаковым образом**.
# То есть мы можем вызвать `animal.speak()` вне зависимости от того, собака это или кот.
# Это упрощает архитектуру, снижает дублирование кода и делает его гибким.
#
# Вместо:
#     if type == "dog": bark()
#     elif type == "cat": meow()
#
# Мы делаем:
#     for animal in animals: animal.speak()
#
# Такой подход делает код более масштабируемым, расширяемым и читаемым.

from abc import ABC, abstractmethod

# --- Абстрактный базовый класс ---
class Animal(ABC):
    """
    Абстрактный класс Animal определяет общий интерфейс для всех животных.
    Метод speak() обязателен к реализации в каждом подклассе.
    """

    @abstractmethod
    def speak(self):
        """
        Абстрактный метод — без реализации.
        Должен быть переопределён в подклассах.
        """
        pass

    @abstractmethod
    def kind(self):
        """
        Ещё один абстрактный метод: должен возвращать тип животного.
        """
        pass


# --- Подкласс Dog ---
class Dog(Animal):
    def speak(self):
        return "Woof!"

    def kind(self):
        return "Собака"


# --- Подкласс Cat ---
class Cat(Animal):
    def speak(self):
        return "Meow!"

    def kind(self):
        return "Кошка"


# --- Подкласс Parrot ---
class Parrot(Animal):
    def speak(self):
        return "I'm a parrot!"

    def kind(self):
        return "Попугай"


# --- Универсальная функция, использующая полиморфизм ---
def describe_animal(animal: Animal):
    """
    Принимает любой объект Animal и вызывает его методы.
    Это пример полиморфизма — один и тот же интерфейс, разная реализация.
    """
    print(f"{animal.kind()} говорит: {animal.speak()}")


# --- Точка входа ---
def main():
    animals = [Dog(), Cat(), Parrot(), Cat(), Cat(), Cat()]

    # Обходим список разных животных и вызываем их поведение
    for animal in animals:
        describe_animal(animal)

    # ❌ Попытка создать экземпляр абстрактного класса вызовет ошибку:
    # animal = Animal()  # TypeError: Can't instantiate abstract class Animal


if __name__ == "__main__":
    main()
