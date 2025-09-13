import random

numbers = [random.randint(-10, 10) for _ in range(15)]
positives = [x for x in numbers if x > 0]
squares = [x**2 for x in numbers]

print("Исходный список:", numbers)
print("Положительные числа:", positives)
print("Квадраты чисел:", squares)