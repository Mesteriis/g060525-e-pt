from __future__ import annotations


class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def dist_to(self, other_point: Point) -> float:
        # TODO: реализовать формулу вычисления расстояния между двумя точками
        pass


# Дано две точки на координатной плоскости
point1 = Point(2, 4)
point2 = Point(5, -2)

dist = point1.dist_to(point2)

# TODO-2: выведите расстояние между точками используя метод dist_to()
print(f"Расстояние между точками = {dist}")
