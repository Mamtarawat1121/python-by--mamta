students = {
    "Aman": {
        "Math": 85,
        "Python": 90,
        "English": 78
    },

    "Riya": {
        "Math": 95,
        "Python": 88,
        "English": 92
    },

    "Rahul": {
        "Math": 75,
        "Python": 80,
        "English": 85
    }
}

highest_student = ""
highest_marks = 0

for name, subjects in students.items():

    total = sum(subjects.values())

    print(name, "Total:", total)

    if total > highest_marks:
        highest_marks = total
        highest_student = name

print("\nTopper:", highest_student)
print("Highest Marks:", highest_marks)