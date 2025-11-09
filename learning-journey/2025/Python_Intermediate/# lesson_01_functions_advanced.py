# lesson_01_functions_advanced.py
# {summary} In this lesson we explore advanced function concepts in Python: default parameters, *args, **kwargs, and lambda functions.

# --------------------------------------
# 1. Default parameters
# --------------------------------------
def greet(name="Fatah", city="Mohmmadia"):
    print(f"Hello {name} from {city}!")

greet()  # uses default values
greet("Sara")  # overrides the first parameter
greet("Ali", "Algeria")  # overrides both

# --------------------------------------
# 2. *args - variable number of positional arguments
# --------------------------------------
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print("Sum of numbers:", add_numbers(5, 10, 15))
print("Sum of more numbers:", add_numbers(1, 2, 3, 4, 5))

# --------------------------------------
# 3. **kwargs - variable number of keyword arguments
# --------------------------------------
def show_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print("\nProfile information:")
show_profile(name="Fatah", age=19, country="Algeria", height=180)

# --------------------------------------
# 4. Mixing parameters
# --------------------------------------
def mix_example(a, b=2, *args, **kwargs):
    print(f"a: {a}, b: {b}")
    print("args:", args)
    print("kwargs:", kwargs)

mix_example(10, 20, 30, 40, x=100, y=200)

# --------------------------------------
# 5. Lambda (anonymous) functions
# --------------------------------------
square = lambda x: x ** 2
print("\nSquare of 5:", square(5))

# Another example - sorting with lambda
students = [("Fatah", 19), ("Sara", 20), ("Ali", 18)]
students.sort(key=lambda x: x[1])
print("Students sorted by age:", students)

# --------------------------------------
# 6. Returning multiple values
# --------------------------------------
def calculate_stats(a, b):
    total = a + b
    average = total / 2
    return total, average

sum_result, avg_result = calculate_stats(10, 20)
print(f"\nTotal: {sum_result}, Average: {avg_result}")

# --------------------------------------
# 7. Nested functions (function inside another)
# --------------------------------------
def outer_function(msg):
    def inner_function():
        print("Inner says:", msg)
    inner_function()

outer_function("Keep learning, Fatah!")

# --------------------------------------
# End of lesson 1
# --------------------------------------
