# Тема: Модуль datetime
import datetime
# Задача 1: Определение текущей даты и времени
# Напишите программу, которая выводит текущие дату и время в формате "YYYY-MM-DD HH:MM:SS".
# Пример: 2024-06-11 14:35:45
now = datetime.datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))

# Задача 2: Вычисление возраста
# Напишите программу, которая принимает дату рождения пользователя в формате "YYYY-MM-DD" и вычисляет его возраст.
dob_str = input("Введите дату рождения (YYYY-MM-DD): ")
dob = datetime.datetime.strptime(dob_str, "%Y-%m-%d").date()
today = datetime.date.today()
age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
print("Возраст:", age)

# Задача 3: Расчет дней до следующего мероприятия
# Напишите программу, которая принимает дату следующего мероприятия в формате "YYYY-MM-DD" и выводит количество дней,
# оставшихся до этой даты.
event_str = input("Введите дату мероприятия (YYYY-MM-DD): ")
event_date = datetime.datetime.strptime(event_str, "%Y-%m-%d").date()
delta = (event_date - today).days
print("До мероприятия осталось дней:", delta)

# Задача 4: Определение дня недели
# Напишите программу, которая принимает дату в формате "YYYY-MM-DD" и выводит день недели для этой даты.
date_str = input("Введите дату (YYYY-MM-DD): ")
weekday = datetime.datetime.strptime(date_str, "%Y-%m-%d").strftime("%A")
print("День недели:", weekday)

# Задача 5: Сравнение двух дат
# Напишите программу, которая принимает две даты в формате "YYYY-MM-DD" и определяет, какая из них позже.
d1 = input("Введите первую дату (YYYY-MM-DD): ")
d2 = input("Введите вторую дату (YYYY-MM-DD): ")
dt1 = datetime.datetime.strptime(d1, "%Y-%m-%d")
dt2 = datetime.datetime.strptime(d2, "%Y-%m-%d")
if dt1 > dt2:
    print("Первая дата позже")
elif dt2 > dt1:
    print("Вторая дата позже")
else:
    print("Даты совпадают")