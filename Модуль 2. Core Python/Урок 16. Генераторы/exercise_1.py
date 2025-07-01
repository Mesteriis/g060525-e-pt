
# Тема: Итераторы и генераторы. Функции-генераторы. Выражения-генераторы

# Задание 1: Напишите функцию, которая создает итератор, возвращающий числа от 1 до заданного числа `n`.
# Обработайте исключение StopIteration
def number_generator(n):
    while True:
        try:
            for number in range(1,n+1):
                yield number
        except StopIteration:
            print("стоп")


get_number = number_generator(7)
print(next(get_number))


# Задание 2: Напишите выражение-генератор, которое возвращает квадраты чисел от 0 до 10.
# Обработайте исключение StopIteration
squares_gen = (x * x for x in range(10))

while True:
    try:
        print(next(squares_gen))
        print(next(squares_gen))
        print(next(squares_gen))
    except StopIteration:
        print("кінець")
        break




# Задание 3: Напишите функцию-генератор, которая принимает предложение и возвращает слова по одному.
# Обработайте исключение StopIteration
def make_word(sentence):
    for word in sentence.split():
        yield word
sentence = "Щось пишу"
word =  make_word(sentence)
while True:
    try:
        print(next(word))
    except StopIteration:
        print("стоп")
        break



