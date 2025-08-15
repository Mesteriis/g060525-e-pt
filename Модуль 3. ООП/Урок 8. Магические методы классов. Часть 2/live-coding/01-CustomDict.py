# __getitem__, __setitem__, __delitem__ — это специальные (магические) методы Python,
# которые позволяют объекту вести себя как словарь, список или другой контейнер при
# использовании квадратных скобок [].
#
# 1. __getitem__(self, key) — вызывается при получении элемента по ключу.
#    Пример: value = obj[key]
#
# 2. __setitem__(self, key, value) — вызывается при установке значения по ключу.
#    Пример: obj[key] = value
#
# 3. __delitem__(self, key) — вызывается при удалении элемента по ключу.
#    Пример: del obj[key]
#
# Это даёт возможность создавать свои собственные контейнеры (словари, списки, кэши и т.д.),
# которые выглядят и работают как встроенные структуры данных, но могут иметь собственную логику.

class CustomDict:
    def __init__(self):
        self.data = {}

    def __getitem__(self, key):
        return self.data[key]

    def __setitem__(self, key, value):
        self.data[key] = value

    def __delitem__(self, key):
        del self.data[key]

    def __repr__(self):
        return repr(self.data)


def main():
    # Тестирование
    cd = CustomDict()
    cd['a'] = 10  # Установка значения
    cd['b'] = 20
    print(cd)  # Output: {'a': 10, 'b': 20}

    print(cd['a'])  # Получение значения, Output: 10

    del cd['a']  # Удаление значения
    print(cd)  # Output: {'b': 20}


if __name__ == '__main__':
    main()
