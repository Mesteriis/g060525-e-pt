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


def check_subclass(cls1, cls2):
    return issubclass(cls1, cls2)


def main():
    # Тестирование
    print(check_subclass(SoftwareEngineer, Engineer))  # Output: True
    print(check_subclass(SoftwareEngineer, Employee))  # Output: True
    print(check_subclass(Manager, Engineer))  # Output: False
    print(check_subclass(Intern, Employee))  # Output: True


if __name__ == "__main__":
    main()
