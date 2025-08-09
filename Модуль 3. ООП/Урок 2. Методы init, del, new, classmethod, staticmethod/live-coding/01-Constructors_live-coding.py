class DerivedClass:
    def __init__(self, name, age):
        """
        Constructor with params
        :param name:
        :param age:
        """
        self.name = name
        print(f"DerivedClass __init__ started for {name}")
        self.age = age
        print(f"DerivedClass __init__ finished for {self.name}, age {self.age}")

    def __del__(self):
        print(f"DerivedClass __del__ called for {self.name}, age {self.age}")


def main():
    # Создание объекта
    print("Creating object...")
    obj = DerivedClass("John", 25)

    # Удаление объекта
    print("Deleting object...")
    del obj


if __name__ == "__main__":
    main()
