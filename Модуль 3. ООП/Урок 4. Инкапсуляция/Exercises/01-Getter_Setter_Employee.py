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
        self.set_name(name)
        self.set_position(position)



    def set_name(self, name):
        if isinstance(name, str):
            self._name= name
        else:
            raise TypeError('name must be a string')
    def get_name(self):
        return self._name
    def set_position(self, position):
        if isinstance(position, str):
            self.__position = position
        else:
            raise TypeError('position must be a string')
    def get_position(self):
        return self.__position

    def get_info(self):
        return {'name': self.get_name(), 'position': self.get_position()}
    
irina = Employee("Валентина", "Ученица немецкого на пайтон")

print(irina.get_info())