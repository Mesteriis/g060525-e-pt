"""
Демонстрация перегрузки арифметических операторов
-------------------------------------------------

В Python мы можем переопределять поведение операторов (+, *, /, //)
для своих классов, реализуя специальные методы:

__add__(self, other)       → a + b
__mul__(self, other)       → a * b
__truediv__(self, other)   → a / b
__floordiv__(self, other)  → a // b

Это полезно, если мы работаем с деньгами, векторами, матрицами,
датами или любыми объектами, где арифметика имеет особый смысл.
"""

class Money:
    def __init__(self, amount):
        self.amount = amount  # сумма в рублях

    def __add__(self, other):
        if isinstance(other, Money):
            return Money(self.amount + other.amount)
        if isinstance(other, (int, float)):
            return Money(self.amount + other)
        return NotImplemented

    def __mul__(self, factor):
        if isinstance(factor, (int, float)):
            return Money(self.amount * factor)
        return NotImplemented

    def __truediv__(self, divisor):
        if isinstance(divisor, (int, float)):
            return Money(self.amount / divisor)
        return NotImplemented

    def __floordiv__(self, divisor):
        if isinstance(divisor, (int, float)):
            return Money(self.amount // divisor)
        return NotImplemented

    def __str__(self):
        return f"{self.amount}₽"


def main():
    wallet1 = Money(1500)
    wallet2 = Money(500)

    print(wallet1 + wallet2)   # 2000₽  (__add__)
    print(wallet1 * 2)         # 3000₽  (__mul__)
    print(wallet1 / 3)         # 500.0₽ (__truediv__)
    print(wallet1 // 400)      # 3₽    (__floordiv__)

    print(wallet1 + 100.5)


if __name__ == "__main__":
    main()
