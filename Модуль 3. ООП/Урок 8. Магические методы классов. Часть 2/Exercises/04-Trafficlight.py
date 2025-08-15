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

class TrafficLight:
    def __init__(self, cycles):
        self.states = ["красный", "зелёный", "жёлтый"]
        self.cycles = cycles
        self._current_state = 0  # индекс текущего состояния
        self._cycle_count = 0  # сколько полных циклов прошло

    def __iter__(self):
        return self

    def __next__(self):
        # Если выполнено нужное количество циклов — завершить
        if self._cycle_count >= self.cycles:
            raise StopIteration

        # Получаем текущее состояние
        state = self.states[self._current_state]

        # Переходим к следующему состоянию
        self._current_state += 1

        # Если дошли до конца списка — новый цикл
        if self._current_state >= len(self.states):
            self._current_state = 0
            self._cycle_count += 1

        print(f"Светофор: {state}")
        return state


# ===== Пример использования =====
def main():
    tl = TrafficLight(2)  # 2 полных цикла
    for state in tl:
        pass  # вывод идёт в __next__


if __name__ == "__main__":
    main()
