
students = {
    "Ram": 85,
    "Ravi": 90,
    "Priya": 95,
    "John": 75
}

for name, marks in students.items():
    print(name, ":", marks)

print("Average marks:", sum(students.values()) / len(students))
