class MathOperations:
    @staticmethod
    def add(a, b):
        """
        Возвращает сумму двух чисел
        """
        return a + b

    @staticmethod
    def subtract(a, b):
        """
        Возвращает разность двух чисел
        """
        return a - b

    @staticmethod
    def multiply(a, b):
        """
        Возвращает произведение двух чисел
        """
        return a * b

    @staticmethod
    def divide(a, b):
        """
        Делит первое число на второе, если деление возможно
        """
        if b == 0:
            return "Ошибка: деление на ноль"
        return a / b


# Пример использования:
if __name__ == "__main__":
    print("Сложение:", MathOperations.add(5, 3))
    print("Вычитание:", MathOperations.subtract(10, 4))
    print("Умножение:", MathOperations.multiply(6, 7))
    print("Деление:", MathOperations.divide(12, 4))
    print("Попытка деления на ноль:", MathOperations.divide(8, 0))
