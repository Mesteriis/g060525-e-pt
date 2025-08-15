# Реализуйте класс Multiplier, который принимает коэффициент множителя
# при создании объекта. При вызове экземпляра как функции
# он должен принимать число и возвращать его, умноженное на коэффициент.
#
# Пример работы:
#   doubler = Multiplier(2)
#   print(doubler(5))   # 10
#   tripler = Multiplier(3)
#   print(tripler(7))   # 21


class Multiplier:
    def __init__(self, factor):
        pass

    def __call__(self, number):
        pass


# Пример работы:
doubler = Multiplier(2)
print(doubler(5))   # 10

tripler = Multiplier(3)
print(tripler(7))   # 21




