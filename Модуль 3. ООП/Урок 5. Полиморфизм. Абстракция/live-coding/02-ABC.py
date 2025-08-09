# === Пример абстракции ===
#
# У нас есть абстрактный класс PaymentMethod с методом pay().
# Любой конкретный платёжный метод обязан реализовать этот метод.
# Это защищает нас от ситуации, когда кто-то "забудет" определить нужное поведение.

from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        """
        Абстрактный метод: должен быть реализован во всех подклассах.
        """
        pass

class CreditCard(PaymentMethod):
    def pay(self, amount):
        return f"Оплата {amount} руб. через кредитную карту."

class PayPal(PaymentMethod):
    def pay(self, amount):
        return f"Оплата {amount} руб. через PayPal."

class Bitcoin(PaymentMethod):
    def pay(self, amount):
        return f"Оплата {amount} BTC через Bitcoin-кошелёк."


def process_payment(method: PaymentMethod, amount):
    print(method.pay(amount))

def main():
    # Создаём разные способы оплаты
    card = CreditCard()
    paypal = PayPal()
    btc = Bitcoin()

    # Обрабатываем оплату — не важно, чем, главное, что это PaymentMethod
    for method in [card, paypal, btc]:
        process_payment(method, 500)

    # Попытка создать PaymentMethod вызовет ошибку
    # p = PaymentMethod()  # TypeError: Can't instantiate abstract class

if __name__ == "__main__":
    main()
