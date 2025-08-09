class Employee:
    pass


class Manager(Employee):
    pass


class Engineer(Employee):
    pass


class Intern(Employee):
    pass


class SoftwareEngineer(Engineer):
    pass


def main():
    # Тестирование
    print(issubclass(SoftwareEngineer, Engineer))  # Output: True
    print(issubclass(SoftwareEngineer, Employee))  # Output: True
    print(issubclass(SoftwareEngineer, object))  # Output: True
    print(issubclass(Manager, Engineer))  # Output: False
    print(issubclass(Intern, Employee))  # Output: True
    print(issubclass(bool, int))  # Output: True


if __name__ == "__main__":
    main()
