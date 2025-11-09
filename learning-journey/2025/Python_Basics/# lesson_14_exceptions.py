# lesson_14_exceptions.py
# {summary} In this lesson we learn about exceptions and error handling in Python.

# -----------------------------
# Basic try-except
# -----------------------------
try:
    number = int(input("Enter a number: "))
    print("You entered:", number)
except ValueError:
    print("That is not a valid number!")

# -----------------------------
# Handling multiple exceptions
# -----------------------------
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
    print("Result:", result)
except ValueError:
    print("You must enter numbers only!")
except ZeroDivisionError:
    print("Division by zero is not allowed!")

# -----------------------------
# Using else and finally
# -----------------------------
try:
    x = int(input("Enter a number: "))
except ValueError:
    print("Invalid input!")
else:
    print("You entered a valid number:", x)
finally:
    print("This will run no matter what.")

# -----------------------------
# Raising exceptions manually
# -----------------------------
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    print("Your age is:", age)

try:
    check_age(19)
    check_age(-5)
except ValueError as e:
    print("Error:", e)

# -----------------------------
# Experiment: try your own exceptions
# -----------------------------
def divide_numbers(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return a / b

try:
    print(divide_numbers(10, 2))
    print(divide_numbers(5, 0))
except ZeroDivisionError as e:
    print("Caught an error:", e)

# -----------------------------
# End of lesson 14
# -----------------------------
