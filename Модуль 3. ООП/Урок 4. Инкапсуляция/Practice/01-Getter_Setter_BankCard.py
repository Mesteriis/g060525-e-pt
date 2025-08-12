import hashlib

class BankCard:
    def __init__(self, number, pin):
        self.set_card_number(number)
        self.set_pin(pin)

    def set_card_number(self, number):
        if not isinstance(number, str):
            raise ValueError("Номер карты должен быть строкой")
        self.__card_number = number

    def get_card_number(self):
        return self.__card_number

    def set_pin(self, pin):
        pin_str = str(pin)
        if pin_str.isdigit() and len(pin_str) == 4:
            self.__pin_hash = hashlib.md5(pin_str.encode()).hexdigest()
        else:
            raise ValueError("PIN должен быть строкой из 4 цифр")

    def check_pin(self, code):
        code_str = str(code)
        if code_str.isdigit() and len(code_str) == 4:
            hashed = hashlib.md5(code_str.encode()).hexdigest()
            return hashed == self.__pin_hash
        return False

    def get_pin(self):
        return "****"

# Пример использования
def main():
    card = BankCard("1234 5678 9012 3456", "1234")
    print("Номер карты:", card.get_card_number())

    print("PIN верен?", card.check_pin("1234"))  # True
    print("PIN верен?", card.check_pin("0000"))  # False

    card.set_pin("9999")
    print("Новый PIN установлен:", card.check_pin("9999"))  # True

    try:
        card.set_pin("12a")  # Ошибка
    except ValueError as e:
        print("Ошибка при установке PIN:", e)

if __name__ == "__main__":
    main()
