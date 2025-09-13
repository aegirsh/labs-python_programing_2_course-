student = {
    "name": "Иван",
    "age": 20,
    "course": "Информатика",
    "grades": [4, 5, 3, 5, 4]
}

print("Имя:", student["name"])
print("Курс:", student["course"])

avg_grade = sum(student["grades"]) / len(student["grades"])
print("Средний балл:", avg_grade)

student["grades"].append(5)
print("Обновлённый словарь:", student)