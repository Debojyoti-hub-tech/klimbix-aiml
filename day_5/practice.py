#Q1
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Not enough money in the account.")
        else:
            self.balance -= amount

    def show_balance(self):
        print("Balance:", self.balance)

#Q2

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


class Student:
    def __init__(self, name, skills):
        self.name = name
        self.skills = skills



students = []

for std_no in range(1, 4):
    name = input(f"Enter student {std_no}'s name: ")
    skills = input("Enter their skills, separated by commas: ").split(",")
    students.append(Student(name, [skill.strip() for skill in skills]))

for student in students:
    print(f"{student.name}: {', '.join(student.skills)}")
