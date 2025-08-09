class Connection:
    active_connections = 0  # статическая переменная

    def __init__(self, user):
        """
        Увеличиваем счётчик подключений при создании объекта
        """
        self.user = user
        Connection.active_connections += 1
        print(f"Подключён пользователь: {self.user}")
        print(f"Всего активных подключений: {Connection.active_connections}")

    def __del__(self):
        """
        Уменьшаем счётчик при удалении объекта
        """
        Connection.active_connections -= 1
        print(f"Отключён пользователь: {self.user}")
        print(f"Осталось активных подключений: {Connection.active_connections}")



print("Инициализация подключений...")
conn1 = Connection("Alice")
conn2 = Connection("Bob")
conn3 = Connection("Charlie")
conn4 = Connection("David")
conn5 = Connection("Eugene")

print('---')
print(conn1.active_connections)
print(conn2.active_connections)
print(conn3.active_connections)
print(conn4.active_connections)
print(conn5.active_connections)
print('---')

print("Удаление одного подключения...")
del conn1

print("Удаление второго подключения...")
del conn2

while True:
    pass

print('После этого сообщения сработает очистка памяти и все пользователи будут удалены')


