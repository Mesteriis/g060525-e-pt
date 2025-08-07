# Задание: Система оплаты — полиморфные стратегии
# Описание:
#
# Смоделируйте систему оплаты, где можно использовать разные платёжные методы.
# Создайте абстрактный класс PaymentMethod с методом pay(amount).
# Реализуйте несколько способов оплаты: CreditCard, PayPal, CryptoWallet.
#
# Требования:
#
# Абстрактный класс PaymentMethod с методом pay(amount).
#
# Подклассы:
#   - CreditCard: принимает номер карты, при вызове pay(amount) выводит
#     "Списано {amount}₽ с карты ****1234"
#   - PayPal: принимает email, при вызове pay(amount) выводит
#     "Оплата {amount}₽ через PayPal ({email})"
#   - CryptoWallet: принимает тип криптовалюты (например, BTC), при вызове pay(amount)
#     выводит "Оплачено {amount}₽ в эквиваленте через криптовалюту {currency}"
#
# Напишите класс Checkout, который:
#   - содержит сумму к оплате,
#   - метод set_payment_method(method), принимающий объект класса PaymentMethod,
#   - метод process_payment(), который вызывает pay() у текущего метода оплаты.
#
# Дополнительно:
# - Проверьте, что переданный метод оплаты является экземпляром PaymentMethod.
# - Если метод оплаты не установлен — вывести ошибку.
#
# Пример:
#   checkout = Checkout(1200)
#   checkout.set_payment_method(PayPal("user@example.com"))
#   checkout.process_payment()
from abc import ABC, abstractmethod

# 🔹 Абстрактный класс, представляющий способ оплаты
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        """Метод оплаты. Должен быть реализован в подклассах."""
        pass

# 🔹 Конкретная реализация оплаты через кредитную карту
class CreditCard(PaymentMethod):
    def __init__(self, card_number):
        self.card_number = card_number

    def pay(self, amount):
        # Показываем только последние 4 цифры
        last_digits = self.card_number[-4:]
        print(f"Списано {amount}₽ с карты ****{last_digits}")

# 🔹 Оплата через PayPal
class PayPal(PaymentMethod):
    def __init__(self, email):
        self.email = email

    def pay(self, amount):
        print(f"Оплата {amount}₽ через PayPal ({self.email})")

# 🔹 Оплата криптовалютой
class CryptoWallet(PaymentMethod):
    def __init__(self, currency):
        self.currency = currency.upper()  # Приводим к верхнему регистру, например: BTC

    def pay(self, amount):
        print(f"Оплачено {amount}₽ в эквиваленте через криптовалюту {self.currency}")

# 🔹 Класс, представляющий процесс оплаты товара
class Checkout:
    def __init__(self, total_amount):
        self.total_amount = total_amount  # Сумма к оплате
        self.payment_method = None        # Пока метод оплаты не задан

    def set_payment_method(self, method):
        # Проверяем, является ли переданный метод наследником PaymentMethod
        if not isinstance(method, PaymentMethod):
            raise TypeError("Метод оплаты должен быть экземпляром класса PaymentMethod")
        self.payment_method = method
        print("Метод оплаты установлен.")

    def process_payment(self):
        if self.payment_method is None:
            print("Ошибка: метод оплаты не установлен.")
        else:
            print("Начинаем оплату...")
            self.payment_method.pay(self.total_amount)
            print("Оплата успешно завершена.")

# 🔹 Точка входа
def main():
    checkout = Checkout(1500)

    # Пример: платим через PayPal
    paypal = PayPal("user@example.com")
    checkout.set_payment_method(paypal)
    checkout.process_payment()

    print()

    # Пример: платим через кредитную карту
    card = CreditCard("1234567890123456")
    checkout.set_payment_method(card)
    checkout.process_payment()

    print()

    # Пример: платим криптовалютой
    crypto = CryptoWallet("eth")
    checkout.set_payment_method(crypto)
    checkout.process_payment()

    print()

    # Пример ошибки: передаём неправильный тип
    try:
        checkout.set_payment_method("наличные")  # не объект PaymentMethod
    except TypeError as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
