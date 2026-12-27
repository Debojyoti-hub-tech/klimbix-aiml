# Student Marks Management System

students = {}

def add_student():
    name = input("Enter student name: ")

    if name in students:
        print("Student already exists!")
        return

    marks = []
    n = int(input("Enter number of subjects: "))

    if n <= 0:
        print("Enter at least one subject!")
        return

    for i in range(n):
        mark = int(input(f"Enter marks for subject {i+1}: "))

        if mark < 0 or mark > 100:
            print("Marks should be between 0 and 100!")
            return

        marks.append(mark)

    students[name] = marks
    print("Student added successfully!")


def calculate_average(name):
    marks = students[name]
    total = sum(marks)
    avg = total / len(marks)
    return avg


def find_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


def show_average():
    name = input("Enter student name: ")

    if name in students:
        avg = calculate_average(name)
        grade = find_grade(avg)

        print("Student:", name)
        print("Average Marks:", round(avg, 2))
        print("Grade:", grade)
    else:
        print("Student not found!")


def show_topper():
    if len(students) == 0:
        print("No students added yet!")
        return

    topper = ""
    highest = 0

    for name in students:
        avg = calculate_average(name)

        if avg > highest:
            highest = avg
            topper = name

    print("Topper:", topper)
    print("Average Marks:", round(highest, 2))


def save_records():
    if len(students) == 0:
        print("No records to save!")
        return

    file = open("marks.txt", "w")

    for name in students:
        avg = calculate_average(name)
        grade = find_grade(avg)

        file.write("Name: " + name + "\n")
        file.write("Marks: " + str(students[name]) + "\n")
        file.write("Average: " + str(round(avg, 2)) + "\n")
        file.write("Grade: " + grade + "\n")

    file.close()
    print("Records saved successfully!")


while True:
    print("\n------ Student Marks Manager -----")
    print("1. Add Student")
    print("2. Show Average and Grade")
    print("3. Show Topper")
    print("4. Save Records")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_average()

    elif choice == "3":
        show_topper()

    elif choice == "4":
        save_records()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")