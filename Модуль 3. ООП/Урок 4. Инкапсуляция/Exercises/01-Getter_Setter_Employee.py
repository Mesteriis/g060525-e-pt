# Задание: Работа с protected-атрибутами в классе Employee
# Описание:
#
# Создайте класс Employee, который будет содержать информацию о сотруднике.
# Используйте protected-атрибуты для хранения имени и должности.
# Добавьте методы для получения и изменения этих атрибутов.
#
# Требования:
#
# Protected-атрибуты: _name и _position.
# Метод get_info, который возвращает строку с именем и должностью.
# Метод set_position, который позволяет изменить должность.
# Проверка в set_position: должность должна быть строкой и не пустой.


class Employee:
    def __init__(self, name, position):
        # Protected-атрибуты (по соглашению, доступен только внутри класса и подклассов)
        self._name = name
        self._position = position

    def get_info(self):
        """
        Возвращает строку с именем и должностью сотрудника.
        """
        return f"Сотрудник: {self._name}, должность: {self._position}"

    def set_position(self, new_position):
        """
        Изменяет должность сотрудника, если передана корректная строка.
        """
        if isinstance(new_position, str) and new_position.strip():
            self._position = new_position.strip()
        else:
            raise ValueError("Должность должна быть непустой строкой")


# Пример использования
def main():
    emp = Employee("Анна Иванова", "менеджер")
    print(emp.get_info())  # Сотрудник: Анна Иванова, должность: менеджер

    emp.set_position("старший менеджер")
    print(emp.get_info())  # Сотрудник: Анна Иванова, должность: старший менеджер

    # Попытка установить некорректную должность
    try:
        emp.set_position("")  # Ошибка
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
