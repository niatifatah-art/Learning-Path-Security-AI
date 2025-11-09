# lesson_05_modules_and_packages.py
# {summary} In this lesson we learn about modules and packages, how to import, organize, and reuse code across multiple files.

# --------------------------------------
# 1. What is a Module?
# --------------------------------------
# A module is simply a Python file (.py) that contains code you can reuse.

# Example: create a file called math_utils.py (in the same folder)
# math_utils.py:
# def add(a, b):
#     return a + b
#
# def multiply(a, b):
#     return a * b

# Then in this file, we can import and use it:
import math  # built-in module
import random  # another built-in module

print("Square root of 16:", math.sqrt(16))
print("Random number between 1 and 10:", random.randint(1, 10))

# Importing our custom module (if you created math_utils.py)
# from math_utils import add, multiply
# print("Addition:", add(5, 7))
# print("Multiplication:", multiply(3, 4))

# --------------------------------------
# 2. Using aliases
# --------------------------------------
import math as m
print("\nCosine of 0:", m.cos(0))

# --------------------------------------
# 3. Exploring module attributes
# --------------------------------------
print("\nMath module attributes:")
print(dir(math))  # lists all functions inside math

# --------------------------------------
# 4. Packages – organizing modules into folders
# --------------------------------------
# Suppose you have this structure:
# utils/
#     __init__.py
#     string_utils.py
#     number_utils.py
#
# In string_utils.py:
# def shout(text):
#     return text.upper() + "!"
#
# In number_utils.py:
# def double(x):
#     return x * 2
#
# You can then do:
# from utils.string_utils import shout
# from utils.number_utils import double
#
# print(shout("hello"))
# print(double(5))

# --------------------------------------
# 5. The __init__.py file
# --------------------------------------
# This file makes a folder behave like a package.
# It can be empty, or it can expose selected functions for direct import.
# Example:
# utils/__init__.py
# from .string_utils import shout
# from .number_utils import double

# --------------------------------------
# 6. Importing specific functions
from math import ceil, floor
print("\nCeil of 5.3:", ceil(5.3))
print("Floor of 5.3:", floor(5.3))

# --------------------------------------
# 7. Importing all (not recommended)
# from math import *
# print(sqrt(9))  # works, but less readable

# --------------------------------------
# 8. The if __name__ == '__main__' pattern
# --------------------------------------
# This lets you run code only when the file is executed directly,
# not when it's imported as a module.

def greet_user(name):
    print(f"Welcome, {name}! You are running the module directly.")

if __name__ == "__main__":
    greet_user("Fatah")
    print("This runs only when executed directly, not on import.")

# --------------------------------------
# End of lesson 5
# --------------------------------------
