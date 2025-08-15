# __getitem__, __setitem__, __delitem__ позволяют кастомным классам вести себя как контейнеры
# (словари, списки и т.д.), но при этом добавлять дополнительную логику.
# В этом примере мы создаём CustomDict, который:
# 1. При установке значения проверяет, что ключ — только строка.
# 2. При изменении или удалении значения логирует операцию.
# 3. Умеет хранить историю изменений.

class CustomDict:
    def __init__(self):
        self.data = {}
        self.history = []  # история операций

    def __getitem__(self, key):
        return self.data[key]

    def __setitem__(self, key, value):
        if not isinstance(key, str):
            raise TypeError("Ключи должны быть строками!")
        self.data[key] = value
        self.history.append(f"SET: {key} = {value}")

    def __delitem__(self, key):
        if key not in self.data:
            raise KeyError(f"Ключ '{key}' не найден!")
        del self.data[key]
        self.history.append(f"DELETE: {key}")

    def __contains__(self, key):
        return key in self.data

    def __len__(self):
        return len(self.data)

    def __repr__(self):
        return f"CustomDict({self.data})"

    def get_history(self):
        return self.history


def main():
    cd = CustomDict()

    cd["a"] = 10
    cd["b"] = 20

    print(cd)  # CustomDict({'a': 10, 'b': 20})

    print(cd["a"])  # 10

    if "b" in cd:
        print("Ключ 'b' найден!")

    del cd["a"]

    print(f"Длина: {len(cd)}")  # 1
    print("История изменений:", cd.get_history())


if __name__ == '__main__':
    main()
