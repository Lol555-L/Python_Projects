#Вариант №22
#Дана строка, состоящая из русских слов, разделенных пробелами (одним или
#несколькими). Найти длину самого длинного слова.

try:
    # Ввод строки
    s = input("Введите строку из русских слов: ")

    # Проверка на пустую строку
    if not s.strip():
        raise ValueError("Строка не может быть пустой")

    # Разбиваем строку на список слов (игнорирует лишние пробелы)
    words = s.split()

    max_len = 0
    longest_word = ""

    # Ищем самое длинное слово
    for word in words:
        if len(word) > max_len:
            max_len = len(word)
            longest_word = word

    print(f"Самое длинное слово: '{longest_word}'")
    print(f"Его длина: {max_len}")

except ValueError as e:
    print(f"Ошибка ввода: {e}")

