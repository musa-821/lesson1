name = "Hodan"


age = 14
if age < 12:
    price = 80
elif age < 18:
    price = 100
elif age < 65:
    price = 130
else:
    price = 90
print(f"Ticket: ${price}")
# With a loop
for i in range(1, 2):
    print(f"Eid Mubarak, contact {i}!")

print("Happy Eid Mubarak to all!", "May your days be filled with joy and blessings.")

a = 5
print(a)

print("Name:", "Ahmed")
print("Age:", 25)

print("Hello\nWorld")
print("Name:\tAhmed")


greeting = f"Hello, {name}!"
print(greeting)  # Hello Hodan

# name = input("What is your name? ")
# print(f"welcome {name}")

a = "123"
b = int(a)
print(b + 2)


students = ["Ahmed", "Hodan", "Ali"]
students.append("Fatima")
print(students[0])
print(students[1])
print(students[2])
print(students[3])

animal_name = "cat"
print(f"animal name is {animal_name}")

price_1 = 5
price_2 = 20.5

print(f"price one is  {price_1:.2f}")
print(f"price two is {price_2:.3f}")

print("hello".capitalize())
print("hello".lower())
print("hello".upper())
print("hello" * 4)

list_123 = [1, 2, 3]
list_123.pop()
list_123.remove(1)
print(list_123)

fruits = ["apple", "banana", "cherry"]
print(fruits)
print(fruits[0])
print(fruits[2])
print(fruits[-1])
fruits.append("orange")
fruits.remove("cherry")
fruits.append("mango")
fruits.append("pineapple")
print(len(fruits))
print(fruits)
for fruit in fruits:
    print(fruit)

numbers = [5, 2, 8, 1, 9, 3, 4, 6, 7]
numbers.sort()
print(numbers)

names = ["Ahmed", "Hodan", "Ahmed", "Nimo", "Hodan"]
unique = set(names)
print(unique)


def great(name):
    print(f"Hello, {name}!")


great("Ahmed")
great("Hodan")
great("Ali")


def is_adult(age):
    return age >= 18


print(is_adult(22))
print(is_adult(15))


def say_hello(name):
    print(f"Hello, {name}!")


say_hello("Ahmed")
say_hello("Hodan")

print("Hello World")  # STRING
print(25)  # INTEGER
print(3.14)  # FLOAT
print(True)  # BOOLEAN

print("Name:", "Ahmed")
print("Age:", 25)

print("Hello\nWorld")  # NEWLINE CHARACTER
print("Name:\tAhmed")  # TAB CHARACTER

name = "Hodan"
name = "ali"
print(name)

age = 22
age = 23
print(age)

name = "hodon"
greeting = "Hello " + name
print(greeting)

name = "ali"
age = 20

print(f"welcone {name} you are {age} years old")

# name = input("What is your name? ")
# print(f"Hello {name}")

# name = input("Name: ")
# city = input("City: ")
# print(f"{name} lives in {city}")

# age = input("Enter your age: ")
# print(type(age))

# age = int(input("Enter your age: "))
# print(type(age))

print(10 + 4)
print(10 - 4)
print(10 / 4)
print(10 * 4)
print(10 // 3)
print(10 % 3)

price = 10 / 3
print(price)

price = 10 / 3
print(round(price, 4))

total = 10 + 5 * 2
total = (10 + 5) * 2
print(total)

name = "Abdifatah"
print(len(name))

name = "aLI"
print(name.upper())
print(name.lower())
print(name.capitalize())

message = "I love Java"
print(message.replace("Java", "Python"))

city = "   Oslo   "
print(city.strip())

name = "Abdifatah"
print(name[0:4])
print(name[0])
print(name[-2])

text = "banana"
print(text.find("Z"))
print(text.count("B"))

budget = 200
rice = 25
chicken = 40
bread = 8
milk = 6

total = rice + chicken + bread + milk
print(f"total: ${total}")
change = budget - total
print(f"Change: ${change}")
print(f"Budget:{budget}")

savings = 320
gym_fee = 50
each_month = savings // gym_fee
print(f"each month:{each_month}")
remainings = savings % gym_fee
print(f"remainings :{remainings}")
print(f"mahad can pay for {each_month} month")
fee = 500
adds = int(10 / 100 * 500)

print(adds)
total = adds + fee
print(total)


# name = input("what is your name:")
# friend = input ("what is the name of your friend:")

# message="wishing you the best"
# print(f"To: {name}")
# print(f"From: {friend.upper()}")
# print(f"Message:{message.capitalize()}")

# name = input("what is your full name:")
# print(name.upper())
# print(name.lower())
# print(len(name.strip()))
# print(f"First:{name[0]}")
# print(f"Last:{name[-1]}")

# # Ask for the user's full name
# full_name = input("Enter your full name: ")

# # Print in uppercase and lowercase
# print("Uppercase:", full_name.upper())
# print("Lowercase:", full_name.lower())

# # Count total letters without spaces
# letters_count = len(full_name.replace(" ", ""))
# print("Total letters:", letters_count)

# # Show first and last letter
# print("First letter:", full_name[0])
# print("Last letter:", full_name[-1])

Total_bill = 85
Friends = 6
Each_pays = Total_bill / Friends
print(f"Total bill: ${Total_bill}")
print(f"Friends: {Friends}")
print(round(Each_pays, 2))

# Name=input("What is your name:")
# year=input("what is your birth year:")
# user_name= Name[0:3] + " " + year
# print(f"your username is: {user_name}")

# name=input("what is your name:")
# coffe=input("How many coffe you want")
# price=5
# print(name.upper())
# print(coffe)
# print(f"Total price is: ${int(coffe)*price}")

# name = input("What is your name: ")
# phone = input("What is your phone number: ")
# email = input("What is your email : ")
# print(f"Name: {name.capitalize()}")
# print(f"Phone: {phone}")
# print(f"Email: {email.lower()}")
# print(f"Email: {len(email)}")

# # Ask for name, phone number, and email
# name = input("Enter your name: ")
# phone = input("Enter your phone number: ")
# email = input("Enter your email: ")

# # Capitalize the name
# capitalized_name = name.capitalize()

# # Count characters in email
# email_length = len(email)

# # Print contact card
# print("\n--- Contact Card ---")
# print("Name:", capitalized_name)
# print("Phone:", phone)
# print("Email:", email)
# print("Email length:", email_length, "characters")

Travellor = input("What is your name:")
Destination = input("Where do you want to travel:")
Days = input("How many days do you want to stay:")
message = f" {Travellor.capitalize()}, is spending {Destination.capitalize()} for {Days} days."
print("---\n Contact Card ")
print(f"Travellor: {Travellor.upper()}")
print(f"Destination: {Destination.capitalize()}")
print(f"Days: {Days}")
print(message)
