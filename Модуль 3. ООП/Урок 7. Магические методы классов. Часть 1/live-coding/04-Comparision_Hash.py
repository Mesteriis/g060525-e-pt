"""
Перегрузка операторов сравнения на примере Student.

Зачем:
- Хотим иметь "естественный" порядок студентов: сперва по GPA (убывание логичнее для рейтинга,
  но здесь для простоты сделаем по возрастанию), затем по имени как тай-брейкер.
- Хотим правильно определять равенство (один и тот же студент по id) и использовать объекты
  в множествах/словарях (значит, нужно согласованно определить __eq__ и __hash__).
- Хотим уметь сортировать списки студентов, искать min/max и т.п., как со встроенными типами.

Идея:
- Равенство (__eq__) — по уникальному идентификатору (student_id).
- Порядок (__lt__) — по кортежу (gpa, name).
- Остальные операторы (<=, >, >=) генерируем через @total_ordering, чтобы не дублировать код.

`@total_ordering` тут используется очень тихо, но по делу — он как раз позволяет нам не писать все методы сравнения вручную.

Сейчас в классе `Student` определены:

* `__eq__` — проверка на равенство по `student_id`
* `__lt__` — "меньше чем" по `(gpa, name)`

И всё!

А вот методы:

* `__le__` (≤)
* `__gt__` (>)
* `__ge__` (≥)

— мы не писали вообще. Их за нас создаёт декоратор `functools.total_ordering`, используя комбинацию `__eq__` и `__lt__`.

Пример:
Если Python встречает `s1 >= s2`, а в классе нет `__ge__`, то `total_ordering` подставит реализацию примерно такого вида:
def __ge__(self, other):
    return not (self < other) or self == other

То есть он автоматом строит недостающие методы из тех, что есть.

Если бы `@total_ordering` убрать, то:
print(s1 >= s2)
— дало бы `TypeError: '>=' not supported between instances of 'Student' and 'Student'`, пока мы сами не реализуем `__ge__`.

"""

from functools import total_ordering


@total_ordering
class Student:
    def __init__(self, student_id: int, name: str, gpa: float):
        # Простая валидация
        if not isinstance(student_id, int):
            raise TypeError("student_id должен быть int")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name должен быть непустой строкой")
        if not isinstance(gpa, (int, float)):
            raise TypeError("gpa должен быть числом")

        self.student_id = student_id
        self.name = name.strip()
        self.gpa = float(gpa)

    # ---------- РАВЕНСТВО ----------

    def __eq__(self, other):
        """
        Логика равенства: один и тот же студент — один и тот же student_id.
        (Даже если имя или gpa поменялись, идентичность остаётся.)
        """
        if isinstance(other, Student):
            return self.student_id == other.student_id
        # Для несравнимых типов — корректно возвращаем NotImplemented,
        # чтобы Python мог попробовать отражённое сравнение.
        return NotImplemented

    def __hash__(self):
        """
        Если объекты равны по __eq__, их хэши тоже должны совпадать.
        Привязываем хэш к student_id (не к gpa/name, чтобы не ломать set/dict при изменениях).
        """
        return hash(self.student_id)

    # ---------- ПОРЯДОК ----------

    def __lt__(self, other):
        """
        "Меньше" — значит идёт раньше при сортировке.
        Порядок задаём по (gpa, name): сначала меньший gpa, при равенстве — по имени.
        Если нужен рейтинг по убыванию gpa — можно сравнивать (-gpa, name) или сортировать с reverse=True.
        """
        if isinstance(other, Student):
            return (self.gpa, self.name) < (other.gpa, other.name)
        return NotImplemented

    # ---------- ПРЕДСТАВЛЕНИЕ ----------

    def __repr__(self):
        return f"Student(id={self.student_id}, name={self.name!r}, gpa={self.gpa})"


def main():
    # Создаём студентов
    s1 = Student(101, "Alice", 3.7)
    s2 = Student(102, "Bob",   3.9)
    s3 = Student(103, "Carol", 3.7)
    s4 = Student(101, "Alice Cooper", 4.0)  # тот же id, значит равен s1 по __eq__

    # --- Равенство и хэшируемость ---
    print("s1 == s4:", s1 == s4)  # True — одинаковый id
    print("s1 != s2:", s1 != s2)  # True — разные id

    students = {s1, s2, s4}       # set использует __hash__ и __eq__
    print("Множество студентов:", students)
    # s4 не добавится как новый элемент, т.к. равен s1 (одинаковый id)

    # --- Порядок / сортировка ---
    group = [s1, s2, s3]
    print("Исходный список:", group)
    print("Сортировка по (gpa, name):", sorted(group))  # благодаря __lt__

    # min/max тоже работают
    print("Минимальный (по (gpa, name)):", min(group))
    print("Максимальный (по (gpa, name)):", max(group))

    # --- Сравнение с другим типом ---
    print("Сравнение с чужим типом:", s1 == 123)   # False (NotImplemented -> False)
    try:
        print(s1 < 123)  # вернёт NotImplemented -> TypeError у Python
    except TypeError as e:
        print("TypeError при сравнении s1 < 123:", e)

    # --- Рейтинг по убыванию gpa ---
    print("Рейтинг по убыванию gpa:", sorted(group, key=lambda st: (st.gpa, st.name), reverse=True))


if __name__ == "__main__":
    main()
