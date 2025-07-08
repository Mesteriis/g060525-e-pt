# Тема: Модуль os

# Задача 1: Создание и удаление директории
# Напишите программу, которая создает новую директорию с именем "test_directory", выводит список всех директорий
# в текущем каталоге, а затем удаляет созданную директорию.
import os
#
# os.mkdir('test_directory')
# print([p for p in os.listdir() if os.path.isdir(p)])
# os.rmdir('test_directory')

# Задача 2: Переименование файла
# Напишите программу, которая создает файл с именем "temp_file.txt",
# записывает в него строку "Temporary content",
# затем переименовывает файл в "renamed_file.txt" и
# выводит список всех файлов в текущем каталоге.
# with open('temp_file.txt', 'w') as f:
#     f.write('Temporary content')
# os.rename('temp_file.txt', 'renamed_file.txt')
# print([p for p in os.listdir() if os.path.isfile(p)])


# Задача 3: Проверка существования файла
# Напишите программу, которая проверяет существование
# файла с именем "example.txt" в текущем каталоге.
# Если файл существует,
# программа должна вывести его размер в байтах.
# Если файл не существует,
# программа должна вывести сообщение "Файл не найден".
# filename = 'examples.py'
# if os.path.exists(filename):
#     print(f'Размер файла {filename}: {os.path.getsize(filename)} байт!')
# else:
#     print('Файл не найден')

# Задача 4: Сравнение размеров файлов
# Напишите программу, которая принимает два имени файлов в текущем каталоге,
# сравнивает их размеры и выводит,
# какой из файлов больше. Если размеры файлов равны,
# программа должна вывести сообщение "Файлы имеют одинаковый размер".
file_1 = input('Имя первого файла: ')
file_2 = input('Имя второго файла: ')

if not os.path.exists(file_1) or not os.path.exists(file_2):
    print('Одного или обоих файлов нет!')
else:
    size_1 = os.path.getsize(file_1)
    size_2 = os.path.getsize(file_2)
    if size_1 == size_2:
        print('Файлы одинаковые')
    else:
        print('Первый файл меньше' if size_1 < size_2 else 'Второй файл меньше')

