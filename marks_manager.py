class MarksManager:
    def __init__(self):
        self.records = {}

    def add_student(self, name, marks):
        name = name.strip()

        if name == "":
            raise ValueError("Enter a name.")
        if name in self.records:
            raise ValueError("This name already exists. Try adding a surname.")
        if len(marks) == 0:
            raise ValueError("Enter at least one mark.")

        for mark in marks:
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100.")

        self.records[name] = marks.copy()

    def average(self, name):
        name = name.strip()
        if name not in self.records:
            raise ValueError("Student not found.")

        marks = self.records[name]
        total = sum(marks)
        return total / len(marks)

    def grade(self, avg):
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

    def topper(self):
        if len(self.records) == 0:
            raise ValueError("Add a student first.")

        # Even a student with 0 marks can be the topper.
        highest = -1
        for name in self.records:
            avg = self.average(name)
            if avg > highest:
                highest = avg
                topper_name = name

        return topper_name

    def save(self, filename="marks.txt"):
        if not self.records:
            raise ValueError("There are no records to save.")
        with open(filename, "w", encoding="utf-8") as file:
            for name, marks in self.records.items():
                avg = self.average(name)
                file.write(f"{name} | Marks: {marks} | Average: {avg:.2f} | Grade: {self.grade(avg)}\n")
            file.write(f"\nTopper: {self.topper()}\n")


def read_marks():
    text = input("Enter marks separated by spaces or commas: ")
    text = text.replace(",", " ")
    marks = []

    for number in text.split():
        try:
            mark = int(number)
        except ValueError:
            raise ValueError("Enter whole numbers only.")
        marks.append(mark)

    return marks


def main():
    manager = MarksManager()
    print("Student Marks Manager")
    print("Saving replaces marks.txt with the current list.")

    while True:
        print("\n1. Add student")
        print("2. Show average and grade")
        print("3. Show topper")
        print("4. Save")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Student name: ").strip()
                marks = read_marks()
                manager.add_student(name, marks)
                print("Added", name)

            elif choice == "2":
                name = input("Student name: ").strip()
                avg = manager.average(name)
                print(f"Average: {avg:.2f}")
                print("Grade:", manager.grade(avg))

            elif choice == "3":
                name = manager.topper()
                avg = manager.average(name)
                print("Topper:", name)
                print(f"Average: {avg:.2f}")

            elif choice == "4":
                manager.save()
                print("Saved to marks.txt.")

            elif choice == "5":
                break

            else:
                print("Choose a number from 1 to 5.")

        except ValueError as error:
            print(error)
        except OSError as error:
            print("Could not save the file:", error)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram closed.")
