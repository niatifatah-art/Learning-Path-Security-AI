# lesson_13_importing_modules.py
# {summary} In this lesson we learn how to use modules in Python to extend functionality.

# -----------------------------
# Importing the math module
# -----------------------------
import math

print("Pi:", math.pi)
print("Square root of 16:", math.sqrt(16))
print("Cosine of 0:", math.cos(0))
print("Factorial of 5:", math.factorial(5))

# -----------------------------
# Importing specific functions
# -----------------------------
from math import pow, ceil, floor

print("2 to the power 3:", pow(2, 3))
print("Ceiling of 2.3:", ceil(2.3))
print("Floor of 2.7:", floor(2.7))

# -----------------------------
# Importing module with alias
# -----------------------------
import random as rnd

print("Random number between 1 and 10:", rnd.randint(1, 10))
print("Random choice from list:", rnd.choice(["apple", "banana", "orange"]))

# -----------------------------
# Using datetime module
# -----------------------------
import datetime

current_date = datetime.date.today()
current_time = datetime.datetime.now()

print("Today's date:", current_date)
print("Current date and time:", current_time)

# -----------------------------
# Experiment: try your own modules
# -----------------------------
# Example: generate random float number
random_float = rnd.uniform(1.0, 5.0)
print("Random float between 1.0 and 5.0:", random_float)

# -----------------------------
# End of lesson 13
# -----------------------------
