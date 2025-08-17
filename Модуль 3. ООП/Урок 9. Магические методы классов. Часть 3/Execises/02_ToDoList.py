# Описание:
# Создать класс TodoList, который:
#
# 1. Хранит список задач в атрибуте tasks.
# 2. При присвоении в tasks чего-то, что не является списком — автоматически оборачивает это в список.
# 3. Если удаляется атрибут tasks — он автоматически создаётся пустым ([]), а не пропадает.
# 4. При запросе несуществующего атрибута — возвращает строку "Не задано".
# 5. Логирует (print) все обращения к атрибутам.
#
# Подсказки по реализации:
#
#  __getattribute__ — логирование любых обращений.
#  __setattr__ — проверка типа при присвоении tasks.
#  __delattr__ — переопределение удаления, чтобы вместо удаления сбрасывать в пустой список.
#  __getattr__ — возврат "Не задано".


class TodoList:
    def __init__(self, tasks= None):
        if tasks is None:
            tasks = None
        self.tasks = tasks

    def __getattribute__ (self, name):
        print(f"Доступ до атрибута: {name}")
        return super().__getattribute__(name)

    def __setattr__ (self, name, value):
        if name == "tasks" and not isinstance(value, list):
            value = [value]
            super().__setattr__( name, value)


    def __delattr__ (self , name):
        if name == "tasks":
            self.tasks = []
        else:
            super().__delattr__(name)


    def __getattr__ (self , name):
        return self.tasks


todo = TodoList()
todo.tasks.append("Купить молоко")
print(todo.tasks)            # [ 'Купить молоко' ]
todo.tasks = "Помыть машину" # Автоматически оборачивается в список
print(todo.tasks)            # [ 'Помыть машину' ]
del todo.tasks               # Сбрасываем, но не удаляем
print(todo.tasks)            # []
print(todo.deadline)
todo.tasks.append("Йога")
print(todo.tasks)



