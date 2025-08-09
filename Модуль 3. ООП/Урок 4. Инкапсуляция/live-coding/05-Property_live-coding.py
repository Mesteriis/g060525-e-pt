class BankAccount:
    def __init__(self, owner, initial_balance):
        self.owner = owner
        self.__balance = 0
        self.balance = initial_balance  # Применяется setter

    @property
    def balance(self):
        """Геттер для баланса"""
        return '$' + str(self.__balance)

    @balance.setter
    def balance(self, value):
        """Сеттер с защитой от отрицательного значения"""
        if value >= 0:
            self.__balance = value
        else:
            raise ValueError("Баланс не может быть отрицательным")

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

def main():
    acc = BankAccount("Иван", 1000)
    print("Баланс:", acc.balance)  # Вызывается геттер
    acc.deposit(500)
    print("После пополнения:", acc.balance)
    acc.withdraw(200)
    print("После снятия:", acc.balance)

    try:
        acc.balance = -100  # Попытка установить некорректное значение
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
