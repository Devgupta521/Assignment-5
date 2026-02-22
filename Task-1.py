students = {'student1': {'Key: Alice', 'value: 98'},
            'student2': {'Key: Bob', 'value: 99'},
            'student3': {'Key: Charlie', 'value: 100'}}
print(students)
user_input = input("Enter a students name: ")
if user_input == 'Alice':
    print("Alice marks: 98")
else:
    print("student not found.")