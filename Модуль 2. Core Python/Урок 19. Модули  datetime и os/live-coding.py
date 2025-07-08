# Тема: Модуль datetime
# Покажите в режиме live-coding и объясните как использовать модуль datetime:
# - получать дату и время,
# - производить с ними сложения и вычитания,
# - конвертировать в строку и обратно.

###
# from datetime import datetime, timedelta, timezone
#
# now = datetime.now()
# print(now)
###

import datetime

# метод .now()
print('# Дата и время')
now = datetime.datetime.now()
print(now)

print()

# метод .today()
print('# Текущая дата')
today = datetime.date.today()  # формат по умолчанию ГГГГ-ММ-ДД
print(today)

print()

# создание объекта даты
print('# Создание объекта даты')
my_date = datetime.date(2020, 2, 12)
print(my_date)
print(type(my_date))  # <class 'datetime.date'>

print()

# создание объекта времени
print('# Создание объекта времени')
my_time = datetime.time(13, 13, 13)
print(my_time)
print(type(my_time))  # <class 'datetime.time'>

print()

# создание объекты даты-времени
print('создание объекты даты-времени')
my_datetime = datetime.datetime(1301, 11, 11, 10, 10, 9)
print(my_datetime)
print(type(my_datetime))  # <class 'datetime.datetime'>

print()

# строка -> время
# метод .strptime(), # p - parsed
date_string = '2023-11-11 22:11:00'
date_object = datetime.datetime.strptime(date_string, '%Y-%m-%d %H:%M:%S')
print(date_object)
print(type(date_string))
print(type(date_object))

print()

# %Y - год с веком (например, 2023)
# %y - год без века (например, 23)
# %m - месяц в виде десятичного числа (01-12)
# %d - день месяца (01-31)
# %H - час (24-часовой формат, 00-23)
# %I - час (12-часовой формат, 01-12)
# %M - минута (00-59)
# %S - секунда (00-61)
# %f - микросекунда (000000-999999)
# %A - полное название дня недели (например, "Monday")
# %a - краткое название дня недели (например, "Mon")
# %B - полное название месяца (например, "January")
# %b - краткое название месяца (например, "Jan")
# %Z - название часового пояса (например, "EST")
# %j - день года (001-366)
# %U - номер недели в году (воскресенье - первый день недели) (00-53)
# %W - номер недели в году (понедельник - первый день недели) (00-53)
# %c - локальное представление даты и времени
# %x - локальное представление даты
# %X - локальное представление времени

# время -> строка
# метод .strftime(), # f - format
now = datetime.datetime.now()
f_date = now.strftime('%d.%m.%Y')
print(f_date)
print(type(now))
print(type(f_date))
print(f'%y: {now.strftime('%y')}')  # год без двух знаков
print(f'%w: {now.strftime('%w')}')  # день недели
print(f'%a: {now.strftime('%a')}')  # день недели буквами
print(f'%r: {now.strftime('%r')}')  # время 12-часовое
print(f'%R: {now.strftime('%R')}')  # время 24-часовое без секунд
print(f'%X: {now.strftime('%X')}')  # время 24-часовое с секундами
print(f'%x: {now.strftime('%x')}')  # дд/мм/гг
print(now.strftime('%H:%M %B\'%y %d'))

print()

# методы для извлечения компонента даты-времени
print('# методы для извлечения компонента даты-времени')
now = datetime.datetime.now()
print(now.year)    # Вывод: текущий год, например, 2024
print(now.month)   # Вывод: текущий месяц, например, 5
print(now.day)     # Вывод: текущий день, например, 21
print(now.hour)    # Вывод: текущий час, например, 15
print(now.minute)  # Вывод: текущая минута, например, 26
print(now.second)  # Вывод: текущая секунда, например, 53

print()
print('разница между двумя датами')
d_1 = datetime.date(2025, 7, 8)
d_2 = datetime.date(1025, 7, 8)
diff = d_1 - d_2
print(type(diff))  # <class 'datetime.timedelta'>
print(diff.days)

print()
print('добавление или вычитание c использованием timedelta')
now = datetime.datetime.now()
after_10_days = now + datetime.timedelta(days=10)
after_9_and_half_weeks = now + datetime.timedelta(weeks=9, days=3, hours=12)
another_after_9_and_half_weeks = now + datetime.timedelta(weeks=9.5)
print(after_10_days)
print(after_9_and_half_weeks)
print(another_after_9_and_half_weeks)


# Тема: Модуль os
# Покажите в режиме live-coding и объясните:
# - Как работать с модулем os.
# - Основные команды: getcwd, listdir, mkdir, remove, rmdir, rename.

import os

# .getcwd()
print('# текущая директория')
print(os.getcwd())

print()

# .chdir()
print('# сменить директорию')
# r - перед строкой - raw-string
# чаще всего нужно для путей
os.chdir(r'C:\Users\Maks\PycharmProjects\g060525-e-pt\Модуль 2. Core Python\Урок 18. Сортировка')
print(os.getcwd())

print()

# .listdir()
# вывод директорий и файлов
files_and_dirs = os.listdir(r'C:\Users\Maks\PycharmProjects\g060525-e-pt')
print(files_and_dirs)

print()

# .mkdir()
# создание папки
os.mkdir('new_dir')

# .rmdir()
# удаление папки
os.rmdir('new_dir')

# .rename()
# переименование файла или папки
os.mkdir('dir_for_rename')
os.rename('dir_for_rename', 'renamed')
os.rmdir('renamed')

# .makedirs()
# создание вложенных папок
os.makedirs('folder_1/folder_2/folder_3')

# .removedirs()
# удаление вложенных папок
os.removedirs('folder_1/folder_2/folder_3')

print()

# .path.exists()
# проверка существования файла или директории
print(os.path.exists('folder_1'))
print(os.path.exists('homework.py'))

print()

# .stat()
# информация о файле
info = os.stat('homework.py')
print(info)

# .system()
# системные команды
os.system('dir')
os.system('echo "Hello terminal"')

print()
# .path.split()
# разделение пути на директорию и файл
p = r'C:\Users\Maks\PycharmProjects\g060525-e-pt\Модуль 2. Core Python\Урок 18. Сортировка\examples.py'
d, f = os.path.split(p)
print(d)
print(f)

print()
# .path.isfile() - является ли путь файлом
# .path.isdir() - является ли путь папкой
print(os.path.isdir(d))
print(os.path.isdir(f))
print(os.path.isfile(d))
print(os.path.isfile(f))

print()
# .path.abspath()
# извлекает абсолютный путь до указанного файла
print(os.path.abspath('examples.py'))
os.chdir(r'C:\Users\Maks\PycharmProjects\g060525-e-pt\Модуль 2. Core Python\Урок 19. Модули  datetime и os')
print(os.path.abspath('examples.py'))

print()
# .path.relpath()
# относительный путь от одной директории к другой
start = os.getcwd()
target = r'C:\Users\Maks\PycharmProjects\g060525-e-pt\.github\scripts\bash\config.sh'
relative_path = os.path.relpath(target, start)
print(relative_path)
