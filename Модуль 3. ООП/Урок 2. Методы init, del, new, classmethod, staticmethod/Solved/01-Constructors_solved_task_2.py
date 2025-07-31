# Задание 2
class Movie:
    def __init__(self, title, director, year):
        """
        Конструктор: сохраняет название, режиссёра и год
        """
        self.title = title
        self.director = director
        self.year = year

    def __str__(self):
        """
        Возвращает строковое представление объекта
        """
        return f"Фильм '{self.title}' (реж. {self.director}, {self.year})"


# Пример использования:
if __name__ == "__main__":
    m = Movie("Паразиты", "Пон Чжун Хо", 2019)
    print(m)
