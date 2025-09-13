import math

def calculate_circle_area(radius):
    return math.pi * radius ** 2

def is_positive(number):
    return number > 0


print("Площадь круга радиусом 3:", calculate_circle_area(3))
print("Число 5 положительное?", is_positive(5))
print("Число -2 положительное?", is_positive(-2))