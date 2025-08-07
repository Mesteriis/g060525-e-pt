# Задание: Класс Report и полиморфный экспорт
# Описание:
#
# Представьте, что у вас есть разные способы экспортировать отчёт: в PDF, в HTML и в TXT.
# Создайте абстрактный класс Exporter с методом export(report).
# Реализуйте три подкласса: PDFExporter, HTMLExporter, TXTExporter.
#
# Требования:
#
# Класс Exporter должен быть абстрактным, с методом export(report).
# Класс Report должен содержать строку текста (self.content).
# Каждый подкласс Exporter реализует метод export() и выводит сообщение:
# например, "Экспортируем отчёт в PDF: <содержание>"
# Напишите функцию export_report(report, exporter), которая вызывает у экспортёра метод export.
# Используйте полиморфизм: exporter может быть любого типа, реализующего метод export().

from abc import ABC, abstractmethod

# --- Абстрактный класс Exporter ---
class Exporter(ABC):
    """
    Абстрактный базовый класс для экспортёров.
    Определяет общий интерфейс export(report), который должен быть реализован.
    """

    @abstractmethod
    def export(self, report):
        """
        Метод для экспорта отчёта. Должен быть реализован в каждом подклассе.
        """
        pass


# --- Конкретные экспортёры ---
class PDFExporter(Exporter):
    def export(self, report):
        print(f"Экспортируем отчёт в PDF: {report.content}")


class HTMLExporter(Exporter):
    def export(self, report):
        print(f"Экспортируем отчёт в HTML: <html><body>{report.content}</body></html>")


class TXTExporter(Exporter):
    def export(self, report):
        print(f"Экспортируем отчёт в TXT: {report.content}")


# --- Класс Report ---
class Report:
    """
    Класс, представляющий текстовый отчёт.
    """
    def __init__(self, content):
        self.content = content


# --- Функция, использующая полиморфизм ---
def export_report(report, exporter):
    """
    Принимает отчёт и объект-экспортёр.
    Вызывает метод export(), не зная тип экспортёра.
    Это и есть полиморфизм.
    """
    exporter.export(report)


# --- Пример использования ---
def main():
    report = Report("Отчёт по продажам за июль")

    pdf = PDFExporter()
    html = HTMLExporter()
    txt = TXTExporter()

    export_report(report, pdf)
    export_report(report, html)
    export_report(report, txt)


if __name__ == "__main__":
    main()
