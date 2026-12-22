# Task 2: Student Grades

grades = {
    "Alice": "A",
    "Bob": "B",
    "Charlie": "C"
}

while True:
    print("\n1. Add a new student")
    print("2. Update a student's grade")
    print("3. Print all student grades")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter grade: ")
        grades[name] = grade
        print(name, "added.")

    elif choice == "2":
        name = input("Enter student name: ")
        if name in grades:
            grade = input("Enter new grade: ")
            grades[name] = grade
            print(name, "updated.")
        else:
            print("Student not found.")

    elif choice == "3":
        print("\nStudent Grades:")
        for name, grade in grades.items():
            print(name, ":", grade)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
