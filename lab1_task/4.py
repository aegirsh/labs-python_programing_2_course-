start = int(input("Введите начало диапазона: "))
end = int(input("Введите конец диапазона: "))

found = False
for i in range(start, end + 1):
    if i % 2 == 0:
        print(i)
        found = True

if not found:
    print("В этом диапазоне нет чётных чисел.")
