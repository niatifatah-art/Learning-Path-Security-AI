# lesson_12_functions.py
# {summary} In this lesson we learn about functions and how to use them in Python.

# -----------------------------
# Defining a simple function
# -----------------------------
def greet():
    print("Hello! Welcome to Python.")

greet()  # Call the function

# -----------------------------
# Function with parameters
# -----------------------------
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Fatah")
greet_person("Ahmed")

# -----------------------------
# Function with multiple parameters
# -----------------------------
def describe_person(name, age, city):
    print(f"{name} is {age} years old and lives in {city}.")

describe_person("Fatah", 19, "Mohmmadia")
describe_person("Sara", 22, "Algiers")

# -----------------------------
# Function with return value
# -----------------------------
def add_numbers(a, b):
    return a + b

result = add_numbers(10, 5)
print("10 + 5 =", result)

# -----------------------------
# Function with default parameters
# -----------------------------
def greet_with_message(name, message="Welcome!"):
    print(f"Hello, {name}! {message}")

greet_with_message("Fatah")
greet_with_message("Ahmed", "Have a great day!")

# -----------------------------
# Experiment: create your own functions
# -----------------------------
def multiply_numbers(x, y):
    return x * y

print("5 * 3 =", multiply_numbers(5, 3))
print("7 * 2 =", multiply_numbers(7, 2))

# -----------------------------
# End of lesson 12
# -----------------------------
