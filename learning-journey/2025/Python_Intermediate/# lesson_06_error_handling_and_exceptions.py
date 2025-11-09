# lesson_06_error_handling_and_exceptions.py
# {summary} In this lesson, we learn how to handle errors and exceptions in Python to make our programs more stable and predictable.

# --------------------------------------
# 1. What are Exceptions?
# --------------------------------------
# Exceptions are runtime errors that stop the execution of your program.
# Example: dividing by zero or using an undefined variable.

# Uncomment to see examples:
# print(10 / 0)  # ZeroDivisionError
# print(x)       # NameError

# --------------------------------------
# 2. The try...except block
# --------------------------------------
# Use try/except to handle exceptions safely.

try:
    number = int(input("Enter a number: "))
    print("100 divided by your number is:", 100 / number)
except ZeroDivisionError:
    print("Error: You cannot divide by zero!")
except ValueError:
    print("Error: Please enter a valid integer!")
except Exception as e:
    print("An unexpected error occurred:", e)

# --------------------------------------
# 3. Using else and finally
# --------------------------------------
# else: executes if no exception occurred.
# finally: always runs (used for cleanup).

try:
    f = open("example.txt", "w")
    f.write("Learning Python error handling.")
except IOError:
    print("File writing failed.")
else:
    print("File written successfully!")
finally:
    f.close()
    print("File closed.")

# --------------------------------------
# 4. Raising exceptions manually
# --------------------------------------
# You can raise your own errors with `raise`.

age = 19
if age < 18:
    raise ValueError("You must be at least 18 years old.")
else:
    print("Access granted!")

# --------------------------------------
# 5. Creating custom exceptions
# --------------------------------------
class NegativeNumberError(Exception):
    """Raised when a negative number is not allowed."""
    pass

def square_root(n):
    if n < 0:
        raise NegativeNumberError("Cannot calculate square root of a negative number.")
    return n ** 0.5

try:
    result = square_root(-9)
    print(result)
except NegativeNumberError as err:
    print("Custom Error:", err)

# --------------------------------------
# 6. Multiple exceptions in one line
# --------------------------------------
try:
    value = int("hello")
except (TypeError, ValueError):
    print("Invalid conversion attempt!")

# --------------------------------------
# 7. Practical mini example
# --------------------------------------
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero!"
    except TypeError:
        return "Inputs must be numbers!"

print(divide(10, 2))
print(divide(10, 0))
print(divide("x", 5))

# --------------------------------------
# End of lesson 6
# --------------------------------------
