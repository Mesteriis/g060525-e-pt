# Класс DiceRoller — симулятор бросков кубика
# При создании объекта передаётся количество бросков.
# __iter__ — возвращает сам объект (итератор).
# __next__ — при каждом вызове возвращает случайное число от 1 до 6.
# Когда все броски выполнены — StopIteration.
#
# Идея: имитируем партию настольной игры, где количество бросков заранее известно.


import random

class DiceRoller:
    def __init__(self, rolls):
        pass

    def __iter__(self):
        pass

    def __next__(self):
        pass


# ===== Пример использования =====
def main():
    game = DiceRoller(5)  # 5 бросков кубика
    for roll in game:
        print(f"Выпало: {roll}")

if __name__ == "__main__":
    main()
