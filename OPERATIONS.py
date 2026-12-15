# ARITHMETIC OPERATORS
price = 5
quantity = 10
total = price * quantity
print(total)
print(price - quantity)
print(price + quantity)
print(price / quantity)
print(price % quantity)
print(price**quantity)
print(total // quantity)

# COMPARISON OPERATORS
a = 5
print(a == 5)
print(a != 5)
print(a > 5)
print(a < 5)
print(a >= 5)
print(a <= 5)
print(a == 10)

# lOGICAL OPERATORS
x = True
y = False
print(x and y)
print(x or y)
print(not x)

# ASSIGMENT OPERATOR
b = 5
b += 2
print(b)

# IDENTICAL OPERATOR
a = [1, 2, 3, 4]
b = a
print(a is b)
print(a is not b)

# MEMBERSHIP OPERATORS
student = ["ahmed", "musa", "abdi"]
print("musa" in student)
print("farah" in student)
print("john" not in student)

# CONTROL FLOW

# IF STATEMENT
age = 18
if age >= 18:
    print("You are eligible to vote.")
elif age < 18:
    print("You are not eligible to vote.")
else:
    print("Invalid age.")

mpesa_balance = 1000
withdraw_amount = 500
if withdraw_amount <= mpesa_balance:
    mpesa_balance = mpesa_balance - withdraw_amount
    print(f"Withdrawal successful. New balance: {mpesa_balance}")
else:
    print("Insufficient balance.")


def check_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


mark = 85
grade = check_grade(mark)
print(f"Your mark is: {mark} and your grade is: {grade}")


# simple calculator
try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    operation = input("Enter the operation (add, subtract, multiply, divide): ")

    if operation == "add":
        result = num1 + num2
    elif operation == "subtract":
        result = num1 - num2
    elif operation == "multiply":
        result = num1 * num2
    elif operation == "divide":
        if num2 != 0:
            result = num1 / num2
        else:
            raise ZeroDivisionError(f"You cannot divide {num1} by {num2}.")
    else:
        raise NameError(
            f"Invalid operation: {operation}. Please enter a valid operation (add, subtract, multiply, divide)."
        )

    print(f"The result of {operation}ing {num1} and {num2} is: {result}")
except ZeroDivisionError as e:
    print(e)
except ValueError:
    print("Invalid value. Please enter numeric values.")
except NameError:
    print(
        "Invalid operation. Please enter a valid operation (add, subtract, multiply, divide)."
    )

# #ZERO DIVISION ERROR
# try:
#     num1 = int(input("Enter the first number: "))
#     num2 = int(input("Enter the second number: "))
#     result = num1 / num2
#     print(f"The result of dividing {num1} by {num2} is: {result}")
# except ZeroDivisionError:
#     print("You cannot divide a number by zero.")
# except ValueError:
#     print("Invalid value. Please enter numeric values.")
