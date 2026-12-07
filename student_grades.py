# Task 2 - Student Grades
# dictionary with student name as key and grade as value

students = {
    "Rahul": "B",
    "Priya": "A",
    "Kiran": "C"
}

while True:
    print("\n--- Student Grades Menu ---")
    print("1. Add new student")
    print("2. Update student grade")
    print("3. Print all grades")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        if name in students:
            print(name, "already exists. Use option 2 to update.")
        else:
            grade = input("Enter grade: ")
            students[name] = grade
            print(name, "added with grade", grade)

    elif choice == "2":
        name = input("Enter student name: ")
        if name in students:
            grade = input("Enter new grade: ")
            students[name] = grade
            print(name, "grade updated to", grade)
        else:
            print(name, "not found.")

    elif choice == "3":
        print("\nAll student grades:")
        for name in students:
            print(name, ":", students[name])

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice, try again.")
