# Задание: Звуковые устройства
# Описание:
#
# Смоделируйте работу звуковых устройств: Колонка (Speaker), Наушники (Headphones) и Гудок (Horn).
# У каждого устройства должен быть метод play(sound), который выводит сообщение о воспроизведении звука.
#
# Требования:
#
# Классы: Speaker, Headphones, Horn.
# У всех должен быть метод play(sound), принимающий строку и выводящий, как устройство воспроизводит звук.
# Например: "Speaker играет: thunder.mp3"
# Напишите функцию test_devices(devices, sound), которая вызывает play(sound) у каждого объекта.
# Используйте полиморфизм: функция не должна зависеть от типа устройства.

# Звуковое устройство: Колонка
class Speaker:
    def play(self, sound):
        print(f"Speaker играет: {sound}")


# Звуковое устройство: Наушники
class Headphones:
    def play(self, sound):
        print(f"Headphones воспроизводят: {sound}")


# Звуковое устройство: Гудок
class Horn:
    def play(self, sound):
        print(f"Horn гудит: {sound}")


# Универсальная функция для теста устройств
def test_devices(devices, sound):
    """
    Принимает список устройств и воспроизводит на каждом звук.
    Используется полиморфизм: метод play вызывается вне зависимости от типа.
    """
    for device in devices:
        device.play(sound)


# Пример использования
def main():
    speaker = Speaker()
    headphones = Headphones()
    horn = Horn()

    devices = [speaker, headphones, horn]
    test_devices(devices, "thunder.mp3")


if __name__ == "__main__":
    main()
