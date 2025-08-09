# Задание 1
class Book:
    def __init__(self, title, author, year):
        """
        Конструктор: инициализирует название, автора и год
        """
        self.title = title
        self.author = author
        self.year = year
        print(f"Книга '{self.title}' ({self.year}) добавлена. Автор: {self.author}")

    def __del__(self):
        """
        Деструктор: выводит сообщение при удалении объекта
        """
        print(f"Книга '{self.title}' автора {self.author} удалена.")


# Пример использования:
if __name__ == "__main__":
    book = Book("1984", "Джордж Оруэлл", 1949)
    del book  # вручную вызываем удаление, чтобы увидеть сообщение
