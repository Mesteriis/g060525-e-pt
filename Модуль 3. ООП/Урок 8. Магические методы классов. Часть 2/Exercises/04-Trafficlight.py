# Класс TrafficLight — светофор
# При создании объекта передаётся количество циклов.
# __iter__ — возвращает сам объект (итератор).
# __next__ — циклично переключает состояния ("красный", "зелёный", "жёлтый").
# После указанного числа полных циклов — StopIteration.
#
# Идея: модель светофора для симуляций дорожного движения.

# Класс TrafficLight — симуляция работы светофора
# Методы:
#   __iter__ — возвращает сам объект (итератор).
#   __next__ — переключает состояния в порядке: "красный" → "зелёный" → "жёлтый".
#              После заданного числа полных циклов — завершает итерацию.

class Trafficlight:
    def __init__(self):
        self.states = ["красный", "зелёный", "жёлтый"]
        self.index = 0

    def __iter__(self):
        return self
    def __next__(self):
        self.index = (self.index + 1) % len(self.states)
        return self.states[self.index]

    def __str__(self):
        return self.states[self.index]

light = Trafficlight()

for _ in range(66):
    next(light)
    print(light)