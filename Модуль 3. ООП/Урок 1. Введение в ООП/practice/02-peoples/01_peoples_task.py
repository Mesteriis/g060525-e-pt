from pprint import pprint

class People:
    def __init__(self, name: str, surname: str, age: int):
        self.name = name
        self.surname = surname
        self.age = age

    def full_name(self) -> str:
        return f"{self.surname} {self.name}"


# Совет: не забывайте, вы можете добавлять в список и удалять из него любых людей, это просто пример!
peoples = [
    People("Иван", "Уткин", 27),
    People("Алена", "Перова", 32),
    People("Василий", "Быстров", 27),
    People("Ольга", "Подгорная", 32),
    People("Петр", "Иванов", 32),
    People("Кирилл", "Подгорный", 30),
    People("Анна", "Подгорная", 39),
]

# TODO-1: найдите самого молодого человека и выведите его Фамилию и Имя
#  Примечание: Если самых молодых несколько, выведите всех
# min_age = min(p.age for p in peoples)
# yongests = [p.full_name() for p in peoples if p.age == min_age]
# print(yongests)

min_age = None
for person in peoples:
    if min_age is None or person.age < min_age:
        min_age = person.age

youngest = []
for person in peoples:
    if person.age == min_age:
        youngest.append(person)

print("Самые молодые:")
for person in youngest:
    print(person.full_name())

print()

# TODO-2: найдите всех одногодок и выведите их Фамилии и Имена
#  Примечание: Если одногодок нет, выведите сообщение "одногодок нет"
age_groups = {}  # ключ - возраст, значение - список людей этого возраста

for person in peoples:
    age = person.age
    if age not in age_groups:
        age_groups[age] = []
    age_groups[age].append(person)


found_flag = False

for age in age_groups:
    if len(age_groups[age]) > 1:
        found_flag = True
        print('Возраст:', age, ':')
        for person in age_groups[age]:
            print('    ', person.full_name())

if not found_flag:
    print('Одногодок нет')