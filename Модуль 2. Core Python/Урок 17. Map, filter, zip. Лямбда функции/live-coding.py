# >>> l = [1, 2]
# >>> x1, x2 = l
# >>> x1
# 1
# >>> x2
# 2
# >>>
# >>> q = [1, 2, 3, 4, 5, 6]
# >>> w_first, *w_center, w_last = q
# >>> w_first
# 1
# >>> w_center
# [2, 3, 4, 5]
# >>> w_last
# 6
# >>> w1, w2, *w345, w6 = q
# >>> w1
# 1
# >>> w2
# 2
# >>> w345
# [3, 4, 5]
# >>> w6
# 6

# Тема: map, filter, zip
# Покажите в режиме live-coding и объясните:
# - Использование функций map, filter, zip
# map — применяет какую-то функцию ко всем элементам последовательности
# map(<функция>, <последовательность>)
print('# map')
def square(x):
    return x * x

numbers = [1, 2, 3, 4, 5]

squares_1 = []
for i in numbers:
    squares_1.append(i * i)
print(squares_1)

squares_2 = map(square, numbers)
print(squares_2)
print(list(squares_2))

print()

# filter — фильтрация последовательности по какому-то правилу
# filter(<функция>, <последовательность>), функция должна возвращать bool
print('# filter')
def is_even(x):
    return x % 2 == 0

even_numbers = filter(is_even, range(1, 11))
print(even_numbers)
print(list(even_numbers))

print()

# zip — объединяет два списка в список кортежей
# zip(<последовательность1>, <последовательность2>)
print('# zip')
names = ['Alice', 'Boris', 'Charlie', 'David', 'Eugene']
ages = [20, 27, 33, 31, 73]
names_ages = zip(names, ages)
print(names_ages)
print(list(names_ages))
names_ages = zip(names, ages)
print(dict(names_ages))

print()

print('# filter 2')
def is_positive(x):
    return x > 0

numbers = [1, 2, -10, 11, 12, 13, -9, -13, 14, 15]
positive_numbers = filter(is_positive, numbers)
print(list(positive_numbers))

print()

print('# filter 3')
def f_is_upper(letter):
    return letter.isupper()  # True на большие буквы, False на маленькие буквы

sentence = 'Они Помогают Трансформировать, Фильтровать и Объединять Данные.'
capital_letters = filter(f_is_upper, sentence)
print(list(capital_letters))

print()
print('# map 2')

def convert_str_to_int(x):
    return int(x)

str_numbers = ["1", "2", "3", "4", "5"]
print(list(map(convert_str_to_int, str_numbers)))
int_numbers = map(int, str_numbers)
print(list(int_numbers))

print()
print('# filter 4')

def word_with_length_longer_than_four(word):
    return len(word) > 4

words = ["apple", "kiwi", "banana", "pear"]
words_more_4 = list(filter(word_with_length_longer_than_four, words))
print(words_more_4)

print()
print('# zip 2')
names = ['Alice', 'Boris', 'Charlie', 'David', 'Eugene']
ages = [20, 27, 33, 31, 73]
places = ['Berlin', 'Hamburg', 'Leipzig', 'Madrid']

for name, age, place in zip(names, ages, places):
    print(f'имя: {name} — возраст: {age} — место: {place}')

# Тема: map, filter, zip для итераторов, генераторов и файлов с лямбда функциями
# Покажите в режиме live-coding и объясните:
# - Использование lambda-функций в map, filter, zip
# - Использование map, filter, zip при работе с генераторами, файлами

print()
print('# lambda — анонимная функция, часто нужна в map, filter, reduce')
def add(x, y):
    return x + y


add = lambda x, y: x + y

print()
print('# lambda + filter')
even_numbers = list(filter(lambda x: x % 2 == 0, range(1, 21)))
print(even_numbers)

print()
print('# lambda + map')
squares_3 = list(map(lambda x: x * x, range(10, 100, 10)))
print(squares_3)

print()
print('# lambda + filter')
sentence = 'Они Помогают Трансформировать, Фильтровать и Объединять Данные.'
sentence_lower = list(filter(lambda letter: letter.islower(), sentence))
print(sentence_lower)

print()
print('# lambda + generator')
def number_generator(n):
    for _ in range(n):
        yield _

gen = number_generator(5)
squared = map(lambda x: x ** 2, gen)
print(list(squared))  # [0, 1, 4, 9, 16]

print()
print('# filter + file')
def file_reader(file_path):
    with open(file_path, 'r') as file:
        for line in file:
            yield line.strip()

lines = file_reader(file_path='data.txt')
filtered_lines = filter(lambda line: 'Python' in line, lines)
print(list(filtered_lines))


print()
print('# reduce')
# reduce — принимает последовательность и объединяет её какой-то функцией
# reduce(<функция>, <последовательность>)
from functools import reduce

nums = [1, 2, 3, 4, 5]
result = reduce(lambda x, y: x * y, nums)  # ((((1 * 2) * 3) * 4) * 5)
mult_nums = result
print(mult_nums)

print()
print('# reduce 2')
places = ['Berlin', 'Hamburg', 'Leipzig', 'Madrid']
places_concat = reduce(lambda x, y: f'{x}, {y}', places)
print(places_concat)

# так же в itertools есть: chain, cycle, count, combinations, groupby