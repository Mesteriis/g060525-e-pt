# Задание: Работа с private-атрибутами в классе BankCard
# Описание:
#
# Создайте класс BankCard, который будет моделировать банковскую карту.
# Храните номер карты и PIN-код как приватные атрибуты.
# Добавьте методы для безопасного доступа и изменения данных.
#
# Требования:
#
# Приватные атрибуты: __card_number и __pin.
# Метод get_card_number, возвращающий номер карты.
# Метод set_pin, изменяющий PIN-код (4 цифры).
# В set_pin должна быть проверка, что PIN — это строка из 4 цифр.


class BankCard:
    def __init__(self, card_number, pin):
        # Приватные атрибуты — с двойным подчёркиванием
        self.__card_number = card_number
        self.__pin = None  # Инициализируем pin, затем задаём через сеттер
        self.set_pin(pin)  # Применим валидацию при создании

    def get_card_number(self):
        """
        Геттер: возвращает номер карты.
        """
        return self.__card_number

    def set_pin(self, new_pin):
        """
        Сеттер: изменяет PIN-код, если он строка из ровно 4 цифр.
        """
        if isinstance(new_pin, str) and new_pin.isdigit() and len(new_pin) == 4:
            self.__pin = new_pin
        else:
            raise ValueError("PIN-код должен быть строкой из 4 цифр")

    def check_pin(self, pin_input):
        """
        Проверяет введённый PIN.
        """
        return pin_input == self.__pin


# Пример использования
def main():
    card = BankCard("1234 5678 9012 3456", "1234")
    print("Номер карты:", card.get_card_number())

    # Проверка корректного ввода PIN-кода
    print("PIN верен?", card.check_pin("1234"))  # True
    print("PIN верен?", card.check_pin("0000"))  # False

    # Попытка изменить PIN на корректный
    card.set_pin("9999")
    print("Новый PIN установлен:", card.check_pin("9999"))

    # Попытка установить неправильный PIN
    try:
        card.set_pin("12a")  # Ошибка
    except ValueError as e:
        print("Ошибка при установке PIN:", e)


if __name__ == "__main__":
    main()
