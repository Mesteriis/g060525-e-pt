# Тема: Обработка исключений (try/except/else/finally)
from django.db.models.expressions import result


# Задача 1: Деление чисел
# Напишите функцию, которая принимает два числа в качестве аргументов и возвращает результат их деления.
# Обработайте исключения для случаев, когда:
# - деление на ноль
# - ввод не числовых значений.

def divide():
    while True:
        try:
            a = float(input("Ведіть число а(ведіть q що б вийти): "))
            b = float(input("Введіть число b: "))
            if a.lower() == "q":
                break
                print("Ви вийшли з програми")
            result = a / b
            return result
        except ZeroDivisionError:
            return "Ошибка: деление на ноль недопустимо."
        except ValueError:
            return  "Ошибка: введите числовые значения."
# print(divide(4,2))
# print(divide(6,0))

print(divide())



# Задача 2: Обработка пользовательского ввода
# Напишите программу, которая запрашивает у пользователя ввод числа и выводит его квадрат.
# Обработайте исключения для случаев, когда ввод не является числом.

def square_input():

    try:
        number_1 = float(input("Введіть число для піднесення в квадрат: "))
        square = number_1 ** 2
        return f"Число в квадраті {square}"
    except ValueError:
        return "Помилка : введено не число!"



print(square_input())
# Задача 3. Вернитесь к задачам предыдущего урока из файла exercise_1 и добавьте в решение обработку возможных ошибок,
# которые могут случиться при работе с файлами (FileNotFoundError, PermissionError, IOError).
# Проверьте, что ошибки обрабатываются на примере FileNotFoundError.

try:
    file = open("output.txt", "w")
    file.write("Привіт, це новий файл!\n")
    file.close()
except FileNotFoundError:
    print("Файл не знайдено!")
except PermissionError:
    print("Немає дозволу на запис")
except IOError:
    print("Інша помилка введення/виведення")
try:
    file = open("output.txt", "r")
    content = file.read()
    print("Вміст файлу output.txt:")
    print(content)
except FileNotFoundError:
    print("Файл не знайдено!")
file.close()
