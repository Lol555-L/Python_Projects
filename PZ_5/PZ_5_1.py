#Вариант №22
#Найти сумму чисел ряда 1,2,3,...,60 с использованием функции нахождения суммы.
#Использовать локальные переменные.

def calculate_summ(start, end):

    #Локальные переменные функции
    total = 0
    i = start
    while i <= end:
        total += i
        i += 1
    return total

#Основная програма
result = calculate_summ(1, 60)
print(f'Сумма чисел ряда от 1 до 60: {result}')