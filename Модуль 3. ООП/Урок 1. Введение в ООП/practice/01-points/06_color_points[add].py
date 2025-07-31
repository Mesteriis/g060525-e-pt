from __future__ import annotations


class Point:
    def __init__(self, x: int, y: int, color: str):
        self.x = x
        self.y = y
        self.color = color

    def dist_to(self, other_point: Point) -> float:
        return ((self.x - other_point.x) ** 2 + (self.y - other_point.y) ** 2) ** 0.5

# Дан список точек нарисованных красным(red) и зеленым(green) цветами
# Точно известно, что точек каждого цвета ровно три, но порядок точек в списке и значение координат произвольные
points = [
    Point(2, 7, "red"),
    Point(12, 7, "green"),
    Point(5, -2, "red"),
    Point(4, 8, "green"),
    Point(10, -2, "green"),
    Point(-12, 0, "red")
]
# Все точки одного цвета соединены линиями и образуют треугольник

# TODO-1: доработайте конструктор class Point для хранения цвета точки
# TODO-2: реализуйте метод dist_to(), для расчета расстояния между точками
# TODO-3: вычислите площади треугольников образованных точками разных цветов

# your core here...
points_by_color = {
    "green": [],
    "blue": [],
    "red": [],
}


for point in points:
    points_by_color[point.color].append(point)


# Функция для расчёта площади треугольника по трём точкам
def triangle_area(p1: Point, p2: Point, p3: Point) -> float:
    return abs(
        p1.x * (p2.y - p3.y)
        + p2.x * (p3.y - p1.y)
        + p3.x * (p1.y - p2.y)
    ) / 2


# Получаем площади
red_area = triangle_area(*points_by_color["red"])
green_area = triangle_area(*points_by_color["green"])

print("Площадь красного треугольника =", red_area)
print("Площадь зеленого треугольника =", green_area)