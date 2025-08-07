# === Пример полиморфизма ===
#
# У нас есть несколько классов: Car, Bicycle, Boat.
# У всех есть метод move(), но реализация у каждого своя.
# Мы не используем общий базовый класс, просто полагаемся на одинаковый интерфейс.
# Это называется "утиный тип" (duck typing) — если объект умеет move(), значит подходит.

class Car:
    def move(self):
        return "Машина едет по дороге"


class Bicycle:
    def move(self):
        return "Велосипед едет по велодорожке"


class Boat:
    def move(self):
        return "Лодка плывёт по воде"


def start_journey(vehicles):
    """
    Принимает список объектов и вызывает у каждого метод move().
    Неважно, какой у них класс — главное, чтобы был метод move().
    """
    for v in vehicles:
        print(v.move())


def main():
    # Создаём список разных транспортов
    garage = [Car(), Bicycle(), Boat(), Bicycle(), Bicycle(), Car(), Bicycle(), Bicycle()]

    # Все объекты вызываются одинаково, благодаря полиморфизму
    start_journey(garage)


if __name__ == "__main__":
    main()
