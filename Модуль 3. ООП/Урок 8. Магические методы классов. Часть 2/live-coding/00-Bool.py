# Создайте класс BankAccount, который будет представлять банковский счет. Класс должен включать следующие функции:
#
# Инкапсуляция: Приватные атрибуты для номера счета и баланса.
# Конструктор: Метод для инициализации объекта с номером счета и начальным балансом.
# Геттеры и сеттеры: Методы для доступа и изменения баланса.
# Магические методы: Методы для добавления и снятия денег (__add__ и __sub__),
# сравнения балансов (__eq__, __lt__, __le__, и т.д.), строкового представления (__str__ и __repr__)

class BankAccount:
    """
    Класс BankAccount — простая модель банковского счёта с поддержкой
    инкапсуляции, геттеров/сеттеров, арифметики и сравнения через магические методы.
    """

    def __init__(self, account_number: str, balance: float = 0.0):
        # Приватные атрибуты
        self.__account_number = account_number
        self.__balance = balance

    # --- Геттер и сеттер для баланса ---

    def get_balance(self):
        """Возвращает текущий баланс."""
        return self.__balance

    def set_balance(self, amount: float):
        """
        Устанавливает новый баланс.
        Баланс не может быть отрицательным.
        """
        if amount < 0:
            raise ValueError("Баланс не может быть отрицательным")
        self.__balance = amount

    # --- Магические методы арифметики ---
    def __add__(self, amount: float):
        """Добавление денег к балансу (возвращает новый объект)."""
        if amount < 0:
            raise ValueError("Нельзя добавить отрицательную сумму")
        return BankAccount(self.__account_number, self.__balance + amount)

    def __sub__(self, amount: float):
        """Снятие денег с баланса (возвращает новый объект)."""
        if amount < 0:
            raise ValueError("Нельзя снять отрицательную сумму")
        if amount > self.__balance:
            raise ValueError("Недостаточно средств")
        return BankAccount(self.__account_number, self.__balance - amount)

    # --- Магические методы сравнения ---
    def __eq__(self, other):
        """Равенство по балансу."""
        if isinstance(other, BankAccount):
            return self.__balance == other.__balance
        return NotImplemented

    def __lt__(self, other):
        """Меньше по балансу."""
        if isinstance(other, BankAccount):
            return self.__balance < other.__balance
        return NotImplemented

    def __le__(self, other):
        """Меньше или равно по балансу."""
        if isinstance(other, BankAccount):
            return self.__balance <= other.__balance
        return NotImplemented

    def __gt__(self, other):
        """Больше по балансу."""
        if isinstance(other, BankAccount):
            return self.__balance > other.__balance
        return NotImplemented

    def __ge__(self, other):
        """Больше или равно по балансу."""
        if isinstance(other, BankAccount):
            return self.__balance >= other.__balance
        return NotImplemented

    def __bool__(self):
        return bool(self.__balance)

    # --- Строковое представление ---
    def __str__(self):
        """Красивый вывод для пользователя."""
        return f"Счёт {self.__account_number}, баланс: {self.__balance:.2f}₽"

    def __repr__(self):
        """Техническое представление объекта."""
        return f"BankAccount(account_number={self.__account_number!r}, balance={self.__balance})"


# Пример использования
if __name__ == "__main__":
    acc1 = BankAccount("12345", 1000)
    acc2 = BankAccount("67890", 500)

    print(acc1)  # Счёт 12345, баланс: 1000.00₽

    # Добавление и снятие денег (создаём новые объекты)
    acc3 = acc1 + 500
    acc4 = acc3 - 200

    print(acc3)  # Счёт 12345, баланс: 1500.00₽
    print(acc4)  # Счёт 12345, баланс: 1300.00₽

    # Сравнение
    print(acc1 > acc2)  # True
    print(acc1 == acc4)  # False

    acc5 = BankAccount("13131313", 1000)
    acc6 = BankAccount("19191919", 0)

    if acc5:  # True
        print(f'{acc5.get_balance()}: Баланс не нулевой')

    if acc6:  # False
        print(f'{acc6.get_balance()}:Баланс не нулевой')
