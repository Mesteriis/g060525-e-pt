# __iter__ и __next__ позволяют создавать как простые, так и очень гибкие итераторы.
# В этом примере мы делаем класс FlexibleCounter:
# 1. __iter__(self) возвращает новый объект-итератор каждый раз,
#    чтобы один и тот же счётчик можно было перебирать в нескольких циклах.
# 2. __next__(self) возвращает текущее значение, пока не достигнут предел.
# 3. Возможности:
#    - можно считать вперёд (start < end, step > 0)
#    - можно считать назад (start > end, step < 0)
#    - можно задавать дробные шаги
#    - можно запускать счётчик несколько раз через метод reset()

class FlexibleCounter:
    def __init__(self, start, end, step=1):
        self.start = start
        self.end = end
        self.step = step
        self.reset()  # Устанавливаем текущую позицию

    def reset(self):
        """Сброс счётчика к начальному значению"""
        self.current = self.start

    def __iter__(self):
        # Возвращаем новый объект-итератор,
        # чтобы можно было использовать FlexibleCounter в нескольких циклах подряд
        counter = FlexibleCounter(self.start, self.end, self.step)
        return counter

    def __next__(self):
        if (self.step > 0 and self.current > self.end) or (self.step < 0 and self.current < self.end):
            raise StopIteration
        value = self.current
        self.current += self.step
        return value


def main():
    print("Счёт вперёд по 1:")
    for num in FlexibleCounter(1, 5, 1):
        print(num, end=" ")  # Output: 1 2 3 4 5
    print("\n")

    print("Счёт назад по 2:")
    for num in FlexibleCounter(10, 0, -2):
        print(num, end=" ")  # Output: 10 8 6 4 2 0
    print("\n")

    print("Дробные шаги:")
    for num in FlexibleCounter(0, 1, 0.25):
        print(num, end=" ")  # Output: 0 0.25 0.5 0.75 1.0
    print("\n")

    print("Перезапуск вручную:")
    counter = FlexibleCounter(3, 5)
    for num in counter:
        print(num, end=" ")  # Output: 3 4 5
    print("\nСнова:")
    counter.reset()
    for num in counter:
        print(num, end=" ")  # Output: 3 4 5


if __name__ == '__main__':
    main()
