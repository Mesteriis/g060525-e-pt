# === Инкапсуляция на примере студента ===
# Задача: запретить некорректные значения имени и оценок, защищать внутреннее состояние.

class Student:
    def __init__(self, name):
        self.set_name(name)
        self.__grades = []  # Приватный список оценок

    def set_name(self, name):
        """
        Сеттер для имени. Только строки и не пустые.
        """
        if isinstance(name, str) and name.strip():
            self.__name = name.strip()
        else:
            raise ValueError("Имя должно быть непустой строкой")

    def get_name(self):
        return self.__name

    def add_grade(self, grade):
        """
        Добавляет оценку от 1 до 5
        """
        if grade in (1, 2, 3, 4, 5):
            self.__grades.append(grade)
        else:
            print("Оценка должна быть от 1 до 5")

    def get_average(self):
        """
        Возвращает среднюю оценку
        """
        if not self.__grades:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def get_grades(self):
        """
        Возвращает копию списка оценок (оригинал не доступен напрямую)
        """
        return list(self.__grades)


def main():
    student = Student("Мария")

    print("Имя студента:", student.get_name())
    student.add_grade(5)
    student.add_grade(4)
    student.add_grade(3)

    print("Оценки:", student.get_grades())
    print("Средняя оценка:", student.get_average())

    # Попытка некорректной оценки
    student.add_grade(6)


if __name__ == "__main__":
    main()
