number = int(input("Enter a number: "))
#EVEN ODD

if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

number = int(input("Enter a number for its multiplication table: "))

#MULTIPLICATION TABLE

for multiplier in range(1, 11):
    print(f"{number} x {multiplier} = {number * multiplier}")

#LOOP
n = int(input("Enter a number to find the sum from 1 to n: "))
total = 0

for _ in range(1, n + 1):
    total += _

print("Sum:", total)

#GAME
s_no = 7
guess = int(input("Guess the secret number: "))

while guess != s_no:
    guess = int(input("Try again: "))

print("Correct!")
