# student grades using dictionary

grades = {"Rahul": "B", "Priya": "A", "Kiran": "C"}

while True:
    print("\n1. Add student")
    print("2. Update grade")
    print("3. Show all grades")
    print("4. Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        name = input("Student name: ")
        if name in grades:
            print("Student already there")
        else:
            g = input("Grade: ")
            grades[name] = g
            print("Added")

    elif ch == "2":
        name = input("Student name: ")
        if name in grades:
            g = input("New grade: ")
            grades[name] = g
            print("Updated")
        else:
            print("Student not found")

    elif ch == "3":
        for name in grades:
            print(name, "-", grades[name])

    elif ch == "4":
        break

    else:
        print("Wrong choice")
