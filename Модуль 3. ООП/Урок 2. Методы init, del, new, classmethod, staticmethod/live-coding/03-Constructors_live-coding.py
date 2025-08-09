class FileSimulator:
    def __init__(self, filename):
        """
        Инициализация "файла"
        """
        self.filename = filename
        self.opened = True
        print(f"Файл '{self.filename}' открыт.")

    def read(self):
        if self.opened:
            print(f"Чтение из файла '{self.filename}'...")
        else:
            print("Файл закрыт. Нельзя читать.")

    def __del__(self):
        """
        При удалении объекта закрываем файл
        """
        if self.opened:
            print(f"Файл '{self.filename}' закрыт автоматически.")
            self.opened = False


def main():
    print("Работа с файлом...")
    file = FileSimulator("data.txt")
    file.read()

    print("Завершение работы с файлом...")
    del file


if __name__ == "__main__":
    main()
