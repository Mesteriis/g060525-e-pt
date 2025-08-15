# Создайте класс AccessLogger, который при вызове экземпляра
# принимает имя пользователя и печатает сообщение вида:
#   "[LOG] Пользователь <имя> вошёл в систему."
# Класс должен хранить список всех пользователей, которые вызывали объект,
# и предоставлять метод get_log(), возвращающий этот список.
#
# Пример работы:
#   logger = AccessLogger()
#   logger("Alice")
#   logger("Bob")
#   print(logger.get_log())  # ['Alice', 'Bob']


class AccessLogger:
    def __init__(self):
        self._log = []

    def __call__(self, username):
        print("[LOG] Пользователь  вошёл в систему.")
        self._log.append(username)
    def get_log(self):
        return self._log







    pass


# Пример работы:
logger = AccessLogger()
logger("Alice")
logger("Bob")
print(logger.get_log())  # ['Alice', 'Bob']
print(logger.get_log())  # ['Alice', 'Bob']
