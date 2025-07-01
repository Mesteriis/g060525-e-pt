# Тема: Генераторы и файлы

# Задача 1: Чтение и фильтрация строк по ключевому слову
# Создайте генератор, который читает строки из файла и возвращает только те строки,
# которые содержат заданное ключевое слово (x_word).
# Программа должна одинаково реагировать на написание слова строчными и заглавными буквами.
# Файл: data.txt

# x_word = 'this'
#
# def lines_be_keys(file_p, x_word):
#     with open(file_p, "r") as file:
#         for line in file:
#             if x_word.lower() in line.lower():
#                 yield line.strip()
#
# file_p = "data.txt"
# chuck_generator = lines_be_keys(file_p, x_word)
# for chuck in chuck_generator:
#     print(chuck)





# Задача 2: Чтение файла по частям и подсчет строк
# Создайте генератор, который читает файл по частям заданного размера (например, 50 байт)
# и подсчитывает количество строк в каждой части.
# Файл: data.txt
# def red_file(file_patch, chunk_size = 50):
#     with open("data.txt","r") as file:
#         while True:
#             chunk = file.read(chunk_size)
#             for lein in file:
#                 yield len(lein)
#             if not chuck :
#                 break
# file_patch = "data.txt"
# chuck_generator = red_file(file_patch)
# for chuck in chuck_generator:
#     print(chuck)







# Задача 3: Поиск строк, содержащих числа
# Создайте генератор, который читает строки из файла и возвращает только те строки, которые содержат числа.
# Файл: data.txt




def read_file_by_chunks(file_path, chunk_size=50):
    with open(file_path, "r", encoding="utf-8") as file:
        while True:
            chunk = file.read(chunk_size)
            if not chunk:
                break
            line_count = chunk.count('\n')  # рахуємо кількість переходів на новий рядок
            yield line_count

file_path = "data.txt"
for i, lines_in_chunk in enumerate(read_file_by_chunks(file_path)):
    print(f"Частина {i + 1}: рядків — {lines_in_chunk}")