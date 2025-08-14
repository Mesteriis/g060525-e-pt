# Класс Translator — переводчик с динамическим словарём
# Методы:
#   __setitem__(eng, rus) — добавить или изменить перевод слова.
#       Перевод может быть строкой или списком переводов.
#   __getitem__(eng) — вернуть перевод слова.
#       Если перевода нет → вернуть "[нет перевода]" и
#       записать в missing.log "Слово eng отсутствует".
#   __delitem__(eng) — удалить слово из словаря.
#
# Идея: симуляция словаря-переводчика с логированием
# отсутствующих слов, как в реальных приложениях-переводчиках.

import os

class Translator:
    def __init__(self):
        self.data = {}

    def __setitem__(self, eng, rus):  # <-- обязательное имя
        self.data[eng] = rus

    def __getitem__(self, eng):
        if eng in self.data:
            return self.data[eng]
        else:
            with open("missing.log", "a", encoding="utf-8") as f:
                f.write(f"Слово {eng} отсутствует\n")
            return "[нет перевода]"

    def __delitem__(self, eng):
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
