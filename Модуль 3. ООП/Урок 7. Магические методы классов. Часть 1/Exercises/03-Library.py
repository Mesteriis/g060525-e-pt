# Описание:
# Смоделируйте библиотеку с книгами.
#
# Требования:
# 1. Инкапсуляция — приватный словарь __books вида {название: автор}.
# 2. Конструктор — принимает необязательный список книг.
# 3. Методы:
#    - add_book(title, author) — добавить книгу.
#    - remove_book(title) — удалить книгу.
#    - find_by_author(author) — вернуть список книг автора.
# 4. Геттеры/сеттеры:
#    - get_books() — вернуть копию словаря.
#    - set_books(new_books) — заменить весь словарь книг.
# 5. Магические методы:
#    - __len__ — количество книг.
#    - __contains__ — проверка наличия книги по названию ("Мастер и Маргарита" in library).
#    - __eq__ — сравнение библиотек по количеству книг.
#    - __str__ — строковое представление.

class Library:
    """
    Класс Library моделирует работу библиотеки с книгами.
    Поддерживает инкапсуляцию, геттеры/сеттеры и магические методы.
    """

    def __init__(self, books=None):
        """
        Конструктор.
        :param books: Словарь {название: автор} или None.
        """
        if books is None:
            self.__books = {}
        else:
            if isinstance(books, dict) and all(isinstance(title, str) and isinstance(author, str) for title, author in books.items()):
                self.__books = books.copy()
            else:
                raise ValueError("Книги должны быть в формате {str: str}")

    # ------------------ Методы работы с книгами ------------------

    def add_book(self, title: str, author: str):
        """Добавляет книгу в библиотеку."""
        if not isinstance(title, str) or not isinstance(author, str):
            raise TypeError("Название и автор должны быть строками")
        self.__books[title] = author

    def remove_book(self, title: str):
        """Удаляет книгу по названию."""
        if title in self.__books:
            del self.__books[title]
        else:
            raise ValueError(f"Книга '{title}' не найдена")

    def find_by_author(self, author: str):
        """Возвращает список книг заданного автора."""
        return [title for title, a in self.__books.items() if a == author]

    # ------------------ Геттеры и сеттеры ------------------

    def get_books(self):
        """Возвращает копию словаря книг."""
        return self.__books.copy()

    def set_books(self, new_books: dict):
        """Заменяет весь список книг (только если формат верный)."""
        if isinstance(new_books, dict) and all(isinstance(title, str) and isinstance(author, str) for title, author in new_books.items()):
            self.__books = new_books.copy()
        else:
            raise ValueError("Книги должны быть в формате {str: str}")

    # ------------------ Магические методы ------------------

    def __len__(self):
        """Возвращает количество книг в библиотеке."""
        return len(self.__books)

    def __contains__(self, title):
        """Проверяет наличие книги по названию."""
        return title in self.__books

    def __eq__(self, other):
        """Сравнивает библиотеки по количеству книг."""
        if isinstance(other, Library):
            return len(self) == len(other)
        return NotImplemented

    def __str__(self):
        """Возвращает строковое представление библиотеки."""
        if not self.__books:
            return "Библиотека пуста"
        books_list = "\n".join([f"{title} — {author}" for title, author in self.__books.items()])
        return f"Библиотека:\n{books_list}"


# ------------------ Пример использования ------------------
if __name__ == "__main__":
    lib1 = Library({"Мастер и Маргарита": "Булгаков", "Преступление и наказание": "Достоевский"})
    lib2 = Library()

    lib2.add_book("Анна Каренина", "Толстой")
    lib2.add_book("Война и мир", "Толстой")

    print(lib1)
    print()
    print(lib2)

    print("\nКниги Толстого в lib2:", lib2.find_by_author("Толстой"))
    print("Есть ли 'Война и мир' в lib2?", "Война и мир" in lib2)
    print("lib1 == lib2?", lib1 == lib2)
    print("Количество книг в lib1:", len(lib1))
