# Описание:
# Нужно создать класс SmartKettle, который:
#
# 1. При включении нагревает воду только до допустимой температуры (макс. 100 °C).
# 2. Если температура не задана при включении — по умолчанию ставит 90 °C.
# 3. При попытке прочитать температуру до включения чайника — выдаёт ошибку.
# 4. Нельзя удалить атрибут is_on (состояние включения/выключения).
# 5. Если запрашивается неизвестный атрибут — возвращает строку "Нет данных".
#
# Подсказки по реализации:
#
#  В __getattribute__ проверять, включён ли чайник при запросе температуры.
#  В __setattr__ проверять диапазон температуры.
#  В __delattr__ запрещать удаление is_on.
#  В __getattr__ возвращать "Нет данных" для отсутствующих атрибутов.


class SmartKettle:
    def __init__(self):
        super().__setattr__('is_on', False)
        super().__setattr__("temperature", 90)

    def turn_on(self, temp= None):
        if temp is  None:
            temp = 90
        self.temperature = temp
        self.is_on = True
    def __getattribute__(self, name):
        if name == "temperature":
            is_on = super().__getattribute__(name)
            if not is_on:
                raise  ValueError("Чайник вимкнений")
        return super().__getattribute__(name)

    def __setattr__(self, name, value):
        if name == 'temperature':
            if value >= 100:
                raise ValueError("Temperature must be an integer")

    def __delattr__(self, name):
        if name == 'is_on':
            raise AttributeError("is_on attribute cannot be deleted")
        super().__delattr__(name)

    def __getattr__(self, name):
        return "Нема "







    pass

# ==== Пример работы ====
k = SmartKettle()
print(k.brand)               # Нет данных (атрибут отсутствует)
try:
    print(k.temperature)     # Ошибка — чайник выключен
except AttributeError as e:
    print(e)
k.is_on = True
try:
    k.temperature = 150           # Ошибка — слишком высокая температура
except ValueError as e:
    print(e)
k.temperature = 95
print(k.temperature)          # 95
