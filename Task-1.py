students = {
            "Alice": 98,
    "Bob": 91,
    "Charlie": 93,
    "David": 92,
            }

name = input("Enter student name: ")

if name in students:
    print(f"{name}'s marks: {students[name]}")
else:
    print("Student not found.")