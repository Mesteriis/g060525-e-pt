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
