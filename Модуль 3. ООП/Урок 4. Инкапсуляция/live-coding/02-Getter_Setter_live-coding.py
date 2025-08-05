# === Инкапсуляция на примере банковского счёта ===
# Задача: скрыть внутренний баланс счёта и предоставить доступ только через методы.

class BankAccount:
    def __init__(self, owner, initial_balance):
        self.owner = owner                     # Публичное поле
        self.__balance = 0                     # Приватный атрибут

        # Устанавливаем начальный баланс только если он неотрицательный
        self.set_balance(initial_balance)

    def get_balance(self):
        """
        Геттер: возвращает текущий баланс
        """
        return self.__balance

    def set_balance(self, amount):
        """
        Сеттер: устанавливает баланс, если он неотрицательный
        """
        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError("Баланс не может быть отрицательным")

    def deposit(self, amount):
        """
        Метод для пополнения счёта
        """
        if amount > 0:
            self.__balance += amount
        else:
            print("Сумма пополнения должна быть положительной")

    def withdraw(self, amount):
        """
        Метод для снятия средств
        """
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Недостаточно средств или некорректная сумма")

def main():
    acc = BankAccount("Иван", 1000)

    print("Владелец счёта:", acc.owner)
    print("Текущий баланс:", acc.get_balance())

    acc.deposit(500)
    print("После пополнения:", acc.get_balance())

    acc.withdraw(300)
    print("После снятия:", acc.get_balance())

    # Пытаемся установить отрицательный баланс напрямую (не получится)
    try:
        acc.set_balance(-100)
    except ValueError as e:
        print("Ошибка при установке баланса:", e)


if __name__ == "__main__":
    main()
