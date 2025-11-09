# lesson_23_modules_imports.py
# {summary} In this lesson we learn how to use modules, import functions, and organize code in Python.

# -----------------------------
# What is a module?
# -----------------------------
# A module is simply a Python file (.py) that contains functions, variables, or classes.
# We can import it into other files to reuse the code.

# -----------------------------
# Importing built-in modules
# -----------------------------
import math

print("Square root of 16:", math.sqrt(16))
print("Pi constant:", math.pi)
print("Factorial of 5:", math.factorial(5))

# -----------------------------
# Importing specific functions from a module
# -----------------------------
from math import sqrt, pow

print("Using sqrt directly:", sqrt(25))
print("2 to the power of 3:", pow(2, 3))

# -----------------------------
# Giving an alias to a module
# -----------------------------
import math as m

print("Cosine of 0:", m.cos(0))
print("Log base e of 10:", m.log(10))

# -----------------------------
# Using the random module
# -----------------------------
import random

print("Random number (0 to 1):", random.random())
print("Random integer between 1 and 10:", random.randint(1, 10))
print("Random choice from list:", random.choice(["apple", "banana", "cherry"]))

# -----------------------------
# Creating your own module (example)
# -----------------------------
# Suppose we create a file called mymodule.py with the following code:
#
# def greet(name):
#     print("Hello,", name)
#
# def add(a, b):
#     return a + b
#
# Then in this file we can import it:
#
# import mymodule
# mymodule.greet("Fatah")
# print(mymodule.add(10, 5))

# -----------------------------
# Using 'from ... import ...' for custom modules
# -----------------------------
# from mymodule import greet, add
# greet("Sara")
# print(add(3, 4))

# -----------------------------
# The dir() function
# -----------------------------
print("Available functions in math module:")
print(dir(math))

# -----------------------------
# Importing everything (not recommended)
# -----------------------------
# from math import *
# print(sin(0))

# -----------------------------
# Experiment: try importing other modules like datetime or os
# -----------------------------
import datetime
print("Current date:", datetime.date.today())

# -----------------------------
# End of lesson 23
# -----------------------------
