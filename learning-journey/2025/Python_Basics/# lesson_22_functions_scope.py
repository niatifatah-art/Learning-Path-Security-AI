# lesson_22_functions_scope.py
# {summary} In this lesson we learn about variable scope (local and global) in Python.

# -----------------------------
# Local variables
# -----------------------------
def my_function():
    message = "Hello from inside the function!"
    print(message)

my_function()

# Trying to access 'message' outside will cause an error:
# print(message)  # Uncomment this line to see the error

# -----------------------------
# Global variables
# -----------------------------
name = "Fatah"  # global variable

def print_name():
    print("Name inside function:", name)

print_name()
print("Name outside function:", name)

# -----------------------------
# Changing global variables inside a function (with 'global' keyword)
# -----------------------------
counter = 0

def increase_counter():
    global counter
    counter += 1
    print("Counter inside function:", counter)

increase_counter()
increase_counter()
print("Counter outside function:", counter)

# -----------------------------
# Local vs Global variable conflict
# -----------------------------
x = 10  # global variable

def test_scope():
    x = 5  # local variable with the same name
    print("Local x:", x)

test_scope()
print("Global x:", x)

# -----------------------------
# Nested functions and scope
# -----------------------------
def outer_function():
    outer_var = "Outer"

    def inner_function():
        inner_var = "Inner"
        print("Accessing outer_var from inner_function:", outer_var)
        print("Inner variable:", inner_var)

    inner_function()
    # print(inner_var)  # Uncomment to see that it's not accessible here

outer_function()

# -----------------------------
# The 'nonlocal' keyword (for nested functions)
# -----------------------------
def outer():
    value = 10
    def inner():
        nonlocal value
        value += 5
        print("Inner value:", value)
    inner()
    print("Outer value:", value)

outer()

# -----------------------------
# Experiment: play with scopes
# -----------------------------
level = 1

def upgrade():
    global level
    level += 1
    print("Level upgraded to:", level)

upgrade()
upgrade()

# -----------------------------
# End of lesson 22
# -----------------------------
