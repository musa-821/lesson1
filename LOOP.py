# WHILE-LOOP

i = 1
while i < 5:
    print(i)
    i += 1


i = 10
while i > 0:
    print(i)
    i -= 1

# number=int(input("Enter a number: "))
# multiply_by=1
# while multiply_by <= 10:
#     product = number * multiply_by
#     print(f"{number} x {multiply_by} = {product}")
#     multiply_by += 1

# for loop

for i in range(1, 6):
    print(i)

for letter in "Python":
    print(letter)

students = ["Alice", "Bob", "Charlie"]
webmail = [student + "@asalilab.org" for student in students]
print(webmail)
for student in students:
    print(student)  # Print each student's name
    print(len(student))  # Print the length of each student's name
    print(student.upper())  # Print the student's name in uppercase
    print(student.lower())  # Print the student's name in lowercase
    print(student[0])  # Print the first letter of each student's name


for i in range(1, 11):
    if i == 2:
        continue
    if i == 8:
        break
    print(i)

numbers = [1, 2, 3, 4, 5, 6, 7]
squared = []
for number in numbers:
    result = number**2
    squared.append(result)
print(squared)

# LIST COMPREHENSIONS
numbers = [2, 4, 6, 7, 8]
squared_numbers = [number**2 for number in numbers]
print(squared_numbers)
