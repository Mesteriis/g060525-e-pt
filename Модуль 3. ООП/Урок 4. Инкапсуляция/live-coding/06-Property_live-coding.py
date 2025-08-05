class Student:
    def __init__(self, name):
        self.__name = None
        self.name = name  # setter сработает здесь
        self.__grades = []

    @property
    def name(self):
        """Геттер для имени"""
        return self.__name

    @name.setter
    def name(self, value):
        """Сеттер с валидацией"""
        if isinstance(value, str) and value.strip():
            self.__name = value.strip()
        else:
            raise ValueError("Имя должно быть непустой строкой")

    def add_grade(self, grade):
        """Добавляет оценку от 1 до 5"""
        if grade in (1, 2, 3, 4, 5):
            self.__grades.append(grade)

    @property
    def average(self):
        """Свойство только для чтения — средний балл"""
        if not self.__grades:
            return 0
        return sum(self.__grades) / len(self.__grades)

    @property
    def grades(self):
        """Безопасный доступ к списку оценок (копия)"""
        return list(self.__grades)


def main():
    s = Student("Мария")
    s.add_grade(5)
    s.add_grade(4)
    s.add_grade(3)

    print("Имя:", s.name)
    print("Оценки:", s.grades)
    print("Средний балл:", s.average)

    try:
        s.name = ""  # Некорректное имя
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
