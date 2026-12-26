#Q1
def is_even(n):
    return n % 2 == 0

#Q2
def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= c:
        return b
    return c

#Q3

goals = []
for _ in range(3):
    goals.append(input(f"Enter your goal no. {_ + 1}: "))

with open('goals.txt','w') as file :
    for _ in range(3):
        file.write(goals[_] + '\n')
file.close()

with open('goals.txt','r') as file :
        print(file.read())
file.close()

# #Q4
try:
    x = float(input("Enter the number to divide: "))
    y = float(input("Enter the divisor: "))
    print("Result:", x / y)
except ValueError:
    print("Please enter valid numbers.")
except ZeroDivisionError:
    print("A number cannot be divided by zero.")
