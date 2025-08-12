"""
ЗАЧЕМ НУЖНЫ __eq__ И __hash__ В PYTHON

__eq__(self, other) — определяет, когда два объекта равны (оператор ==).
__hash__(self) — возвращает целое число, используемое для быстрого поиска
в структурах данных, построенных на хеш-таблицах (set, dict, frozenset).

Правило согласованности:
    Если a == b → hash(a) == hash(b)
Обратное не обязательно (коллизии возможны).

Где это применяется:
    - Ключи словарей (dict)
    - Элементы множеств (set, frozenset)
    - Внутренние структуры Python, где нужен быстрый доступ по ключу

Практические рекомендации:
    1. В __eq__ и __hash__ используйте одни и те же поля.
    2. Эти поля должны быть неизменяемыми (или не меняться после добавления в set/dict).
    3. Если объект изменяемый — лучше сделать его нехешируемым (не определять __hash__).
    4. Возвращайте NotImplemented в __eq__, если не умеете сравнивать с данным типом.

Пример ниже:
    Класс Point хранит координаты точки (x, y).
    Равенство и хеш определяются по координатам.
    Это позволяет:
        - Убирать дубликаты точек в set
        - Использовать Point как ключ dict
"""

class Point:
    def __init__(self, x: int, y: int):
        self.x = int(x)
        self.y = int(y)

    def __eq__(self, other):
        if isinstance(other, Point):
            return (self.x, self.y) == (other.x, other.y)
        return NotImplemented

    def __hash__(self):
        return hash((self.x, self.y))  # кортеж гарантированно хешируемый

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


def main():
    p1 = Point(1, 2)
    p2 = Point(1, 2)
    p3 = Point(2, 3)

    print(p1 == p2)  # True — координаты одинаковые
    print(hash(p1), hash(p2))  # одинаковые хеши
    print(p1 == p3)  # False

    points_set = {p1, p2, p3}  # p2 не добавится — дубликат p1
    print(points_set)

    points_dict = {p1: "A", p3: "B"}
    print(points_dict[p2])  # "A" — p2 равен p1, ключ найден по хешу и eq


if __name__ == "__main__":
    main()
