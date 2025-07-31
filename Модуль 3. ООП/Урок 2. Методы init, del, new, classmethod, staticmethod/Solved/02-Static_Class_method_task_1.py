class Library:
    total_books = 0      # Общее количество книг во всех библиотеках
    library_count = 0    # Количество созданных библиотек

    def __init__(self):
        """
        Конструктор увеличивает счётчик библиотек при создании новой библиотеки
        """
        Library.library_count += 1
        print(f"Создана библиотека №{Library.library_count}")

    @classmethod
    def get_total_books(cls):
        """
        Возвращает общее количество книг
        """
        return cls.total_books

    @classmethod
    def add_books(cls, count):
        """
        Добавляет указанное количество книг ко всем библиотекам
        """
        cls.total_books += count
        print(f"Добавлено {count} книг. Всего книг: {cls.total_books}")


# Пример использования:
if __name__ == "__main__":
    lib1 = Library()
    Library.add_books(120)

    lib2 = Library()
    Library.add_books(80)

    print(f"Всего книг во всех библиотеках: {Library.get_total_books()}")
    print(f"Количество библиотек: {Library.library_count}")
