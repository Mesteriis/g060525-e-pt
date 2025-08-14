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
<<<<<<< HEAD
        # Словарь переводов: {английское_слово: перевод}
        self._dictionary = {}
        self._missing_log = "missing.log"

    def __setitem__(self, eng, rus):
        """Добавить или изменить перевод слова.
        Перевод может быть строкой или списком переводов."""
        if isinstance(rus, (str, list)):
            self._dictionary[eng] = rus
        else:
            raise TypeError("Перевод должен быть строкой или списком строк.")

    def __getitem__(self, eng):
        """Вернуть перевод слова.
        Если перевода нет → вернуть '[нет перевода]' и записать в missing.log."""
        if eng in self._dictionary:
            return self._dictionary[eng]
        else:
            self._log_missing(eng)
            return "[нет перевода]"

    def __delitem__(self, eng):
        """Удалить слово из словаря."""
        if eng in self._dictionary:
            del self._dictionary[eng]
        else:
            print(f"Слово '{eng}' отсутствует в словаре")

    def _log_missing(self, eng):
        """Записывает отсутствующее слово в файл missing.log."""
        with open(self._missing_log, "a", encoding="utf-8") as f:
            f.write(f"Слово '{eng}' отсутствует\n")
=======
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
>>>>>>> c6e885671318df7d340dad4d39bd5cc815199a93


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