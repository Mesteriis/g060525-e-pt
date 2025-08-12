"""
Демонстрация functools.total_ordering
--------------------------------------

Обычно, если мы хотим сравнивать объекты (<, <=, >, >=, ==, !=),
нужно определить __eq__ и ещё ВСЕ методы сравнения вручную.

@total_ordering позволяет:
1. Определить только __eq__ и ОДИН из (__lt__, __le__, __gt__, __ge__).
2. Остальные методы он сгенерирует автоматически.

Экономит время, снижает вероятность ошибок.
"""

from functools import total_ordering


@total_ordering
class Box:
    def __init__(self, volume):
        self.volume = volume

    def __eq__(self, other):
        if isinstance(other, Box):
            return self.volume == other.volume
        if isinstance(other, int):
            return self.volume == int
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Box):
            return self.volume < other.volume
        if isinstance(other, int):
            return self.volume < int
        return NotImplemented

    def __str__(self):
        return f"Box({self.volume})"


def main():
    b1 = Box(10)
    b2 = Box(15)
    b3 = Box(10)

    print(b1 == b3)  # True  (__eq__)
    print(b1 != b2)  # True  (__ne__ генерируется автоматически)
    print(b1 < b2)   # True  (__lt__)
    print(b1 <= b3)  # True  (__le__ генерируется автоматически)
    print(b1 > b2)   # False (__gt__ генерируется автоматически)
    print(b2 >= b1)  # True  (__ge__ генерируется автоматически)

    print(dir(b1))
if __name__ == "__main__":
    main()
