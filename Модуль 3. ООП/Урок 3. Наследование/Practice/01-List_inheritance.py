# Наследование от встроенного типа list
# Задача:
#
# Создайте класс, который наследует от встроенного типа list и добавляет дополнительные методы.
# Используйте функцию issubclass() для проверки, является ли созданный класс подклассом list.
#
# Шаги:
# Создайте класс CustomList, который наследует от list.
# Добавьте метод sum для вычисления суммы всех элементов списка.
# Добавьте метод mean для вычисления среднего значения элементов списка.
# Напишите функцию, которая принимает класс и проверяет, является ли он подклассом list с помощью issubclass().
# Протестируйте функцию и методы CustomList.
#
# Реализация:
# Наследование от list: Класс CustomList наследуется от list и добавляет методы sum и mean.
# Функция проверки: Функция check_list_subclass использует issubclass для проверки,
# является ли переданный класс подклассом list.
# Тестирование: Примеры показывают использование новых методов CustomList и проверку,
# является ли CustomList подклассом list.

class CustomList(list):
    def __init__(self, l):
        for i in l:
            if not isinstance(i, int):
                print('Введите только целые числа')
                return None
        super().__init__(l)

    def sum(self):
        return sum(self)

    def mean(self):
        return sum(self) / len(self) if len(self) != 0 else 0


def check_list_subclass(cls):
    return issubclass(cls, list)


custom_list = CustomList([10, 20, 30, 40, 50])
print(custom_list.mean())
print(custom_list.sum())

print(check_list_subclass(CustomList))