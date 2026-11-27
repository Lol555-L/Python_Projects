#Вариант №22
#Дан список размера N и целые числа K и L (1 < K ≤ L ≤ N). Найти среднее
#арифметическое всех элементов списка, кроме элементов с номерами от K до L
#включительно.

import random

# Ввод размера списка с обработкой исключений
try:
    n = int(input("Введите размер списка N: "))
    if n <= 0:
        raise ValueError("N должно быть больше 0")

    k = int(input("Введите K: "))
    l = int(input("Введите L: "))

    if not (1 < k <= l <= n):
        raise ValueError("Должно выполняться условие 1 < K <= L <= N")

    # Генерируем список случайных чисел для примера
    a = [random.randint(1, 20) for _ in range(n)]
    print(f"Исходный список: {a}")

    # Делаем срезы (K-1, так как индексы начинаются с 0)
    part1 = a[:k - 1]
    part2 = a[l:]

    # Объединяем оставшиеся элементы
    filtered_list = part1 + part2

    # Считаем среднее арифметическое
    average = sum(filtered_list) / len(filtered_list)

    print(f"Элементы, кроме K..L: {filtered_list}")
    print(f"Среднее арифметическое: {average:.2f}")

except ValueError as e:
    print(f"Ошибка ввода: {e}")