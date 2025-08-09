class Person:
    def __init__(self, name, birthday, passport, bankcard):
        self.name = name
        self.birthday = birthday
        self.passport = passport
        self.bankcard = bankcard

    def __str__(self):  # магический метод, возникает при выполнении функции print() на экземпляре класса
        return f'Имя: {self.name}\nДата Рождения: {self.birthday})'


alice = Person('Alice', '29.02.1988', '1001 100001', '4444 4444 4444 4444')
bob = Person('Bob', '11.11.1111', '1111 111111', '1111 1111 1111 1111')
harry = Person('Harry', '31.07.1980', '1234 567890', '1234 5678 9876 5432')

print(harry)
print(harry.name)
print(alice.name)

persons = [
    Person('David', '29.02.1988', '1001 100001', '4444 4444 4444 4444'),
    Person('Eugene', '11.11.1111', '1111 111111', '1111 1111 1111 1111'),
    Person('Frank', '31.07.1980', '1234 567890', '1234 5678 9876 5432')
]

print()
print(persons[0].name)
print(persons[1].name)
print(persons[2].name)

print()
print(persons[0])
print(persons[1])
print(persons[2])