#Q1
marks = []

for i in range(5):
    mark = float(input(f"Enter marks for subject {i+1}: "))
    marks.append(mark)

average = sum(marks) / len(marks)
print("Average:", average)
print("Highest:", max(marks))
print("Lowest:", min(marks))

#Q2

friends = {}

for _ in range(4):
    friend = input("Enter a friend's name: ")
    language = input(f"What is {friend}'s favourite programming language? ")
    friends[friend] = language

for friend, language in friends.items():
    print(f"{friend} likes {language}.")

#Q3

sentence = input("Enter a sentence: ")
words = sentence.lower().split()

count = {}

for word in words:
    count[word] = count.get(word, 0) + 1

print(count)

#Q4
even_numbers = [number for number in range(1, 51) if number % 2 == 0]
print(even_numbers)
