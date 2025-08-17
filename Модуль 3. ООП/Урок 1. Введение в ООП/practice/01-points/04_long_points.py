from __future__ import annotations


class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def dist_to(self, other_point: Point) -> float:
        return ((self.x - other_point.x) ** 2 + (self.y - other_point.y) ** 2) ** 0.5


# Дан список из произвольного количества точек:
points = [Point(2, 7), Point(12, 70), Point(5, -2), Point(10, -16), Point(-12, 0)]

zero_point = Point(0, 0)

min_distance = float('inf')
point_b = None

for i in range(len(points)):
    for j in range(i + 1, len(points)):
        dist = points[i].dist_to(points[j])
        if dist < min_distance:
            min_distance = dist
            point_a = points[i]
            point_b = points[j]

# Виводимо результат
print(f"Найближчі точки: A({point_a.x}, {point_a.y}) і B({point_b.x}, {point_b.y})")
print(f"Відстань між ними: {min_distance:.2f}")


