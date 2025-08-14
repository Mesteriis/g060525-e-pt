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
        self.rolls = rolls
        self._current_roll = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._current_roll >= self.rolls:
            raise StopIteration
        self._current_roll += 1
        return random.randint(1, 6)


# ===== Пример использования =====
def main():
    game = DiceRoller(5)  # 5 бросков кубика
    for roll in game:
        print(f"Выпало: {roll}")

if __name__ == "__main__":
    main()
