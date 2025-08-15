# Класс Playlist — воспроизведение треков
# При создании объекта передаётся список треков (строки).
# __iter__ — возвращает сам объект (итератор).
# __next__ — при каждом вызове возвращает следующий трек и выводит сообщение
# "Сейчас играет: {track}".
# Когда треки заканчиваются — StopIteration.
#
# Идея: симуляция музыкального плеера с последовательным воспроизведением.

# Класс Playlist — симуляция музыкального плеера
# Методы:
#   __iter__ — возвращает сам объект (итератор).
#   __next__ — при каждом вызове возвращает следующий трек и выводит сообщение.
#       Если треки закончились — StopIteration.

class Playlist:
    def __init__(self, tracks):
        self.tracks = tracks
        self._index = 0  # текущая позиция трека

    def __iter__(self):
        """Возвращает сам объект итератора"""
        return self

    def __next__(self):
        """Возвращает следующий трек.
        Если треков больше нет — завершает итерацию."""
        if self._index >= len(self.tracks):
            raise StopIteration
        track = self.tracks[self._index]
        self._index += 1
        print(f"Сейчас играет: {track}")
        return track


# ===== Пример использования =====
def main():
    playlist = Playlist([
        "The Beatles — Hey Jude",
        "Nirvana — Smells Like Teen Spirit",
        "Queen — Bohemian Rhapsody"
    ])

    for song in playlist:
        pass  # вывод идёт в __next__

if __name__ == "__main__":
    main()
