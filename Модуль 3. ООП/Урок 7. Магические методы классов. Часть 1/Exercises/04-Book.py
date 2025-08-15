# Описание:
# Реализуйте класс Book, который представляет книгу по названию и автору.
#
# Требования:
# 1. Приватные атрибуты __title и __author.
# 2. Конструктор — принимает название и автора.
# 3. Методы:
#    - get_description() — возвращает "<название> — <автор>".
# 4. Магические методы:
#    - __eq__ — книги равны, если совпадают название и автор.
#    - __hash__ — возвращает хэш на основе кортежа (название, автор).
#    - __str__ — человекочитаемый формат.
#
# Пример использования:
# books = {Book("1984", "Orwell"), Book("1984", "Orwell"), Book("Brave New World", "Huxley")}
# len(books)  # 2

class Book:
    """
    Класс Book представляет книгу по названию и автору.
    Использует __eq__ и __hash__, чтобы объекты можно было сравнивать и хранить в set/dict без дубликатов.
    """

    def __init__(self, title: str, author: str):
        """Инициализация приватных атрибутов."""
        if not isinstance(title, str) or not isinstance(author, str):
            raise TypeError("Название и автор должны быть строками")
        self.__title = title
        self.__author = author

    def get_description(self) -> str:
        """Возвращает строку вида '<название> — <автор>'."""
        return f"{self.__title} — {self.__author}"

    def __eq__(self, other):
        """Две книги равны, если у них одинаковое название и автор."""
        if isinstance(other, Book):
            return self.__title == other.__title and self.__author == other.__author
        return NotImplemented

    def __hash__(self):
        """
        Возвращает хэш объекта.
        Это нужно, чтобы Book можно было хранить в set или использовать как ключ в dict.
        Хэш строим на основе кортежа (название, автор).
        """
        return hash((self.__title, self.__author))

    def __str__(self):
        """Возвращает человекочитаемый формат (для print)."""
        return self.get_description()


# ---------------- Пример использования ----------------
if __name__ == "__main__":
    books = {
        Book("1984", "Orwell"),
        Book("1984", "Orwell"),
        Book("Brave New World", "Huxley")
    }
    print("Содержимое множества:")
    for book in books:
        print(book)

    print("Количество уникальных книг:", len(books))
