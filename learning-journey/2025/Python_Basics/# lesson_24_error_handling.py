# lesson_24_error_handling.py
# {summary} In this lesson we learn how to handle errors and exceptions in Python.

# -----------------------------
# What is an Exception?
# -----------------------------
# An exception is an error that occurs during program execution.
# Instead of crashing, we can handle it gracefully using try-except blocks.

# -----------------------------
# Basic try-except
# -----------------------------
try:
    number = int(input("Enter a number: "))
    print("You entered:", number)
except ValueError:
    print("That was not a valid number!")

# -----------------------------
# Handling multiple exceptions
# -----------------------------
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
except ValueError:
    print("Value error occurred.")
finally:
    print("This always runs, no matter what.")

# -----------------------------
# Using else with try-except
# -----------------------------
try:
    num = int(input("Enter a positive number: "))
except ValueError:
    print("Invalid input!")
else:
    print("Good! You entered:", num)

# -----------------------------
# Nested try-except
# -----------------------------
try:
    a = int(input("Enter number A: "))
    b = int(input("Enter number B: "))
    try:
        result = a / b
        print("Result:", result)
    except ZeroDivisionError:
        print("You cannot divide by zero!")
except ValueError:
    print("Invalid input, please enter numbers only.")

# -----------------------------
# Raising exceptions manually
# -----------------------------
def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return a / b

try:
    print(divide(10, 0))
except ZeroDivisionError as e:
    print("Caught error:", e)

# -----------------------------
# Custom exceptions
# -----------------------------
class AgeError(Exception):
    pass

def check_age(age):
    if age < 0:
        raise AgeError("Age cannot be negative!")
    print("Your age is valid:", age)

try:
    check_age(-5)
except AgeError as e:
    print("Custom exception caught:", e)

# -----------------------------
# End of lesson 24
# -----------------------------
