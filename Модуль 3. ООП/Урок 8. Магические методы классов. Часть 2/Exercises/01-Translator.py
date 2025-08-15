import os

class Translator:
    def __init__(self):
        self.data = {}

            self.data[eng] = rus

        if eng in self.data:
            return self.data[eng]
        else:
            with open("missing.log", "a", encoding="utf-8") as f:
                f.write(f"Слово {eng} отсутствует\n")
            return "[нет перевода]"

        if eng in self.data:
            del self.data[eng]


# ===== Пример использования =====
translator = Translator()

# Добавляем переводы
translator["apple"] = "яблоко"
translator["run"] = ["бежать", "работать", "запускать"]

# Получаем существующий перевод
print(translator["apple"])  # яблоко

# Получаем отсутствующий перевод (логируется)
print(translator["table"])  # [нет перевода]

# Удаляем перевод
del translator["run"]

# Удаляем отсутствующее слово
del translator["chair"]

# Проверим содержимое missing.log
if os.path.exists("missing.log"):
    with open("missing.log", "r", encoding="utf-8") as f:
        print("\nЛог отсутствующих слов:\n", f.read())