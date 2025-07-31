class User:
    def __init__(self, name, email):
        """
        Конструктор с проверкой email через staticmethod
        """
        self.name = name
        if self.validate_email(email):
            self.email = email
            print(f"Пользователь {self.name} зарегистрирован с email: {self.email}")
        else:
            raise ValueError("Неверный формат email")

    @staticmethod
    def validate_email(email):
        """
        Проверяет, что email содержит символ '@' и точку после него
        """
        return "@" in email and "." in email.split("@")[-1]


def main():
    u1 = User("Alice", "alice@example.com")  # ОК
    u2 = User("Bob", "bobexample.com")       # Ошибка


if __name__ == "__main__":
    main()
