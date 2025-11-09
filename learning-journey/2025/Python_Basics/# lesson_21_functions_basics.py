# lesson_21_functions_basics.py
# {summary} In this lesson we learn how to define and use functions in Python.

# -----------------------------
# What is a function?
# -----------------------------
# A function is a reusable block of code that performs a specific task.

# -----------------------------
# Defining a simple function
# -----------------------------
def greet():
    print("Hello, welcome to Python lessons!")

# Calling the function
greet()

# -----------------------------
# Function with parameters
# -----------------------------
def greet_person(name):
    print("Hello,", name + "!")

greet_person("Fatah")
greet_person("Sara")

# -----------------------------
# Function with multiple parameters
# -----------------------------
def introduce(name, age, city):
    print(f"My name is {name}, I am {age} years old, and I live in {city}.")

introduce("Fatah", 19, "Mohmmadia")

# -----------------------------
# Function with return value
# -----------------------------
def add(a, b):
    return a + b

result = add(10, 5)
print("Sum:", result)

# -----------------------------
# Function that returns multiple values
# -----------------------------
def get_stats(numbers):
    total = sum(numbers)
    avg = total / len(numbers)
    return total, avg

numbers = [10, 20, 30, 40]
total, avg = get_stats(numbers)
print("Total:", total)
print("Average:", avg)

# -----------------------------
# Default parameter values
# -----------------------------
def greet_user(name="Guest"):
    print("Welcome,", name)

greet_user()
greet_user("Ahmed")

# -----------------------------
# Keyword arguments
# -----------------------------
def show_info(name, age, country):
    print(f"Name: {name}, Age: {age}, Country: {country}")

show_info(age=19, country="Algeria", name="Fatah")

# -----------------------------
# Functions calling other functions
# -----------------------------
def calculate_area(radius):
    return 3.14 * radius**2

def show_area(radius):
    area = calculate_area(radius)
    print(f"The area of a circle with radius {radius} is {area}")

show_area(5)

# -----------------------------
# End of lesson 21
# -----------------------------
