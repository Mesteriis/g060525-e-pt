# Задание: Форматирование данных через полиморфизм
# Описание:
#
# Создайте абстрактный класс Formatter с методом format(data), который преобразует строку.
# Реализуйте несколько форматеров: UpperCaseFormatter, LowerCaseFormatter и TitleFormatter.
#
# Требования:
#
# Абстрактный класс Formatter с методом format(data).
# Подклассы:
#   - UpperCaseFormatter — переводит строку в верхний регистр.
#   - LowerCaseFormatter — в нижний.
#   - TitleFormatter — делает заголовок (каждое слово с заглавной буквы).
# Напишите функцию apply_formatters(formatters, data), которая применяет каждую стратегию к строке.
# Используйте полиморфизм — все форматеры должны быть взаимозаменяемы.
from abc import ABC, abstractmethod

# Абстрактный базовый класс Formatter
class Formatter(ABC):
    @abstractmethod
    def format(self, data: str) -> str:
        """
        Абстрактный метод, который должен быть реализован
        в каждом конкретном форматере.
        Принимает строку и возвращает форматированную строку.
        """
        pass

# Форматер, переводящий строку в верхний регистр
class UpperCaseFormatter(Formatter):
    def format(self, data: str) -> str:
        return data.upper()

# Форматер, переводящий строку в нижний регистр
class LowerCaseFormatter(Formatter):
    def format(self, data: str) -> str:
        return data.lower()

# Форматер, превращающий строку в заголовок (каждое слово с большой буквы)
class TitleFormatter(Formatter):
    def format(self, data: str) -> str:
        return data.title()

# Функция, применяющая список форматеров к одной строке
def apply_formatters(formatters: list[Formatter], data: str):
    """
    Принимает список объектов типа Formatter и строку data.
    Вызывает метод format() у каждого форматера и выводит результат.
    """
    for formatter in formatters:
        print(formatter.format(data))

# Демонстрация работы
def main():
    # Исходная строка
    text = "hello world from python"

    # Создаём экземпляры всех форматеров
    formatters = [
        UpperCaseFormatter(),
        LowerCaseFormatter(),
        TitleFormatter()
    ]

    # Применяем форматирование
    apply_formatters(formatters, text)

if __name__ == "__main__":
    main()
