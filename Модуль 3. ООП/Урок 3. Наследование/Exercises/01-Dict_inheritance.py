# Наследование от встроенного типа dict.
#
# Создайте класс, который наследует от встроенного типа dict и добавляет дополнительные методы.
# Используйте функцию issubclass() для проверки, является ли созданный класс подклассом dict.
#
# Шаги:
# Создайте класс CustomDict, который наследует от dict.
# Добавьте метод invert, который возвращает новый словарь с инвертированными ключами и значениями.
# Добавьте метод merge, который объединяет текущий словарь с другим словарем.
# Напишите функцию, которая принимает класс и проверяет, является ли он подклассом dict с помощью issubclass().
# Протестируйте функцию и методы CustomDict.

# Класс CustomDict наследует от встроенного dict
class CustomDict(dict):
    def invert(self):
        """
        Возвращает новый словарь, в котором ключи и значения поменяны местами.
        Предполагается, что значения уникальны и могут быть ключами.
        """
        return CustomDict({value: key for key, value in self.items()})

    def merge(self, other_dict):
        """
        Объединяет текущий словарь с другим словарём.
        Возвращает новый объект CustomDict.
        """
        merged = self.copy()            # создаём копию текущего словаря
        merged.update(other_dict)       # добавляем пары из другого словаря
        return CustomDict(merged)


# Функция для проверки, является ли класс наследником dict
def is_dict_subclass(cls):
    return issubclass(cls, dict)


# Пример использования
def main():
    # Создаём объект CustomDict
    cd = CustomDict({"a": 1, "b": 2, "c": 3})
    print("Исходный словарь:", cd)

    # Инвертируем его
    inverted = cd.invert()
    print("Инвертированный:", inverted)

    # Объединяем с другим словарём
    merged = cd.merge({"d": 4, "e": 5})
    print("Объединённый:", merged)

    # Проверяем, является ли CustomDict подклассом dict
    print("CustomDict — подкласс dict?", is_dict_subclass(CustomDict))

    # Проверим также для обычного списка
    print("list — подкласс dict?", is_dict_subclass(list))


if __name__ == "__main__":
    main()
