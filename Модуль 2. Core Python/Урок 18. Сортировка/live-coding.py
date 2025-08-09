# Тема: Сортировка с использованием sort и sorted
# Покажите в режиме live-coding и объясните:
# - Как выполняется сортировка через sort и sorted;
# - Как выполнять сортировку по ключу.

# .sort() — метод. Вызывается от списка. Меняет список => присвоение не требуется.
# sorted() — функция. Используется для коллекций. Не меняет коллекцию => может понадобиться присвоение.

print('# .sort()')
numbers = [4, 2, 4, 1, 3, 1, 10, 9]
numbers.sort()  # метод ничего не возвращает, просто меняет список
# numbers = numbers.sort() <— не сработает
print(numbers)

print()
print('# лексикографический порядок')
print('вода' < 'водяной')  # True
print('вода' < 'водопровод')  # True
print('водопровод' < 'водяной')  # True

sentence = 'Сортировка с использованием sort() и sorted() в Python.'
sentence_list = list(sentence)
sentence_list.sort()
print(sentence_list)


print()
print('# sorted() с key')
names = ['Anna', 'Christy', 'David', 'Frank', 'Bob', 'Ella']

names_sorted_lex = sorted(names)
print(names)  # ['Anna', 'Christy', 'David', 'Frank', 'Bob', 'Ella']
print(names_sorted_lex)  # ['Anna', 'Bob', 'Christy', 'David', 'Ella', 'Frank']

names_sorted_len = sorted(names, key=len)
print(names_sorted_len)  # ['Bob', 'Anna', 'Ella', 'David', 'Frank', 'Christy']

print()
print('# sorted() + lambda')
data = [(3, 'b'), (2, 'a'), (1, 'c')]
data_sorted_1 = sorted(data)
print(data_sorted_1)

# def sort_by_value(item):
#     return item[1]
# data_sorted_2 = sorted(data, key=sort_by_value)

data_sorted_2 = sorted(data, key=lambda x: x[1])
print(data_sorted_2)


print()
print('# sorted() 2')
fruits = ['PINEAPPLE', 'apple', 'date', 'Banana', 'MeLoN', 'Strawberry']
fruits_sorted = sorted(fruits, key=lambda x: x.upper())
print(fruits_sorted)

fruits_sorted_reversed = sorted(fruits, key=lambda x: x.upper(), reverse=True)
print(fruits_sorted_reversed)

print()
print('# sorted() + dict')
my_dict = {
    'banana': 3,
    'apple': 4,
    'cherry': 1,
    'date': 2
}
my_dict_sorted_keys = sorted(my_dict)
print(my_dict_sorted_keys)
my_dict_sorted_vals = sorted(my_dict.items(), key=lambda x: x[1])  # .items() возвращает список кортежей (ключ, значение)
print(my_dict_sorted_vals)


# Тема: Cортировка с all, any, isinstance
# Покажите в режиме live-coding и объясните:
# - Как использовать isinstance, all и any при сортировке.
# isinstance() — проверка типа данных
# isinstance(<объект>, <тип_данных>)
print('# isinstance()')
x = 5
print(isinstance(x, int))  # True
print(isinstance(x, float))  # False
print(isinstance(x, str))  # False
print(isinstance(x, list))  # False
print(isinstance(x, (int, list)))  # True


print()
print('# isinstance() 2')
data = [2, 1, 10, 11, 'a', '13', 0, 'h']
numbers = list(filter(lambda n: isinstance(n, int), data))
# numbers = list(filter(lambda n: type(n) == int, data))  # не рекомендуется

numbers.sort()
print(numbers)

print()
print('# all() и any()')
# all() — возвращает True, если все элементы соответствуют условию
# any() — возвращает True, если хотя бы один элемент соответствуют условию
digits = list(range(1, 11))

print(all(d > 5 for d in digits))  # False
print(any(d > 5 for d in digits))  # True

if all(d < 100 for d in digits):
    sorted_data_1 = sorted(digits)
    print(sorted_data_1)

if any(d > 9 for d in digits):
    sorted_data_2 = sorted(digits, reverse=True)
    print(sorted_data_2)
