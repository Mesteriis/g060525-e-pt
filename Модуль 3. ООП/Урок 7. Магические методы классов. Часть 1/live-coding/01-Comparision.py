"""
Демонстрация перегрузки операторов сравнения в Python на примере класса Person.

Зачем это нужно:
--------------------------------
В Python мы можем переопределять магические методы (__eq__, __lt__, __gt__ и т.д.),
чтобы объекты нашего класса можно было сравнивать так же, как встроенные типы
(int, str и др.).

Пример применения:
- Сортировка объектов по возрасту или имени.
- Сравнение сущностей по определённым критериям (не обязательно по всем атрибутам).
- Упрощение кода: возможность использовать обычные операторы (==, <, >=) вместо ручных проверок.

В этом примере:
- Класс Person сравнивается по имени и возрасту для равенства (==).
- Для остальных операторов (<, <=, >, >=) сравнение идёт только по возрасту.
- Для наглядности добавлен __repr__, чтобы объект красиво выводился в консоль.
"""

class Person:
    def __init__(self, name, age):
        # Имя и возраст — публичные атрибуты
        self.name = name
        self.age = age

    def __eq__(self, other):
        """
        Оператор ==.
        Два объекта считаются равными, если у них совпадают имя и возраст.
        """
        if isinstance(other, Person):
            return self.age == other.age
        if isinstance(other, int):
            return self.age == other
        return False  # Сравнение с объектом другого типа всегда False

    def __ne__(self, other):
        """
        Оператор !=.
        Логическое отрицание __eq__.
        """
        return not self.__eq__(other)

    def __lt__(self, other):
        """
        Оператор <.
        Сравниваем только по возрасту.
        """
        if isinstance(other, Person):
            return self.age < other.age
        return NotImplemented  # Сообщаем Python, что тип неподдерживаемый

    def __le__(self, other):
        """
        Оператор <=.
        Сравниваем только по возрасту.
        """
        if isinstance(other, Person):
            return self.age <= other.age
        return NotImplemented

    def __gt__(self, other):
        """
        Оператор >.
        Сравниваем только по возрасту.
        """
        if isinstance(other, Person):
            return self.age > other.age
        return NotImplemented

    def __ge__(self, other):
        """
        Оператор >=.
        Сравниваем только по возрасту.
        """
        if isinstance(other, Person):
            return self.age >= other.age
        return NotImplemented

    def __repr__(self):
        """
        Техническое представление объекта.
        Используется в интерактивной консоли и для отладки.
        """
        return f"Person(name={self.name!r}, age={self.age})"

    def __str__(self):
        return f"{self.name}: {self.age}"


def main():
    # Создаём несколько объектов для тестирования
    p1 = Person("Alice", 30)
    p2 = Person("Bob", 25)
    p3 = Person("Alice", 30)
    p4 = Person("Charlie", 30)

    # Проверка равенства
    print(p1 == p3)   # True, потому что имя и возраст совпадают
    print(p1 != p2)   # True, потому что отличаются имя и возраст

    # Проверка порядка
    print(p1 < p2)    # False, потому что 30 < 25 — ложь
    print(p1 <= p3)   # True, потому что возраст одинаковый
    print(p1 > p2)    # True, потому что 30 > 25
    print(p1 >= p3)   # True, потому что возраст одинаковый
    print(p1 == p4)
    print(f'Alice age is 30? {p1 == 30}')
    print(p1)


if __name__ == "__main__":
    main()
