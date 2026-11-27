#Вариант №22
#Описать функцию Mean(X, Y, AMean, GMean), вычисляющую среднее
#арифметическое AMean = (X+Y)/2 и среднее геометрическое GMean = y/X Y двух
#положительных чисел X и Y (X и Y — входные, AMean и GMean — выходные
#параметры вещественного типа). С помощью этой функции найти среднее
#арифметическое и среднее геометрическое для пар (A, B), (A, C), (A, D), если даны
#A, B, C, D.

import math

def mean(x, y):
    # Вычисление средних
    amean = (x + y) / 2
    gmean = math.sqrt(x * y)
    return amean, gmean

# Функция для проверки корректного ввода положительных чисел
def get_positive_number(prompt):
    val = input(prompt)
    while type(val) != float:
        try:
            val = float(val)
            if val <= 0:
                print("Число должно быть больше 0!")
                val = input(prompt)
        except ValueError:
            print("Неправильно ввели!")
            val = input(prompt)
    return val

# Ввод данных
a = get_positive_number("Введите A: ")
b = get_positive_number("Введите B: ")
c = get_positive_number("Введите C: ")
d = get_positive_number("Введите D: ")

# Вызовы функции и вывод
am_ab, gm_ab = mean(a, b)
print(f"Для пары (A, B): AMean = {am_ab:.2f}, GMean = {gm_ab:.2f}")

am_ac, gm_ac = mean(a, c)
print(f"Для пары (A, C): AMean = {am_ac:.2f}, GMean = {gm_ac:.2f}")

am_ad, gm_ad = mean(a, d)
print(f"Для пары (A, D): AMean = {am_ad:.2f}, GMean = {gm_ad:.2f}")