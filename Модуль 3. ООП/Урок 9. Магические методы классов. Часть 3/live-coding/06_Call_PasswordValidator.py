class PasswordValidator:
    def __init__(self, correct_password):
        # Сохраняем правильный пароль
        self.correct_password = correct_password

    def __call__(self, password):
        """
        Метод __call__ принимает введённый пароль,
        сравнивает его с правильным и возвращает True/False.
        """
        if password == self.correct_password:
            print("Доступ разрешён ✅")
            return True
        else:
            print("Доступ запрещён ❌")
            return False


check_pass = PasswordValidator("qwerty")
check_pass("1234")    # Доступ запрещён
check_pass("qwerty")  # Доступ разрешён
