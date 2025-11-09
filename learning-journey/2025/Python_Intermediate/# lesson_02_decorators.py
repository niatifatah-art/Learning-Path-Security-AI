# lesson_02_decorators.py
# {summary} In this lesson we learn how to use and create decorators in Python to modify function behavior dynamically.

# --------------------------------------
# 1. What is a decorator?
# --------------------------------------
# A decorator is a function that takes another function as input
# and adds extra functionality to it — without changing its code.

# Example: a simple decorator that logs function calls
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished function: {func.__name__}")
        return result
    return wrapper


# --------------------------------------
# 2. Applying a decorator manually
# --------------------------------------
def say_hello():
    print("Hello, world!")

decorated = logger(say_hello)
decorated()

# --------------------------------------
# 3. Using the @ syntax (syntactic sugar)
# --------------------------------------
@logger
def greet(name):
    print(f"Welcome, {name}!")

greet("Fatah")

# --------------------------------------
# 4. Decorators with arguments
# --------------------------------------
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def motivate():
    print("Keep pushing forward, never stop!")

motivate()

# --------------------------------------
# 5. Combining multiple decorators
# --------------------------------------
def emphasize(func):
    def wrapper(*args, **kwargs):
        print("🔥🔥🔥")
        func(*args, **kwargs)
        print("🔥🔥🔥")
    return wrapper

@logger
@emphasize
def say_quote():
    print("Discipline beats motivation.")

say_quote()

# --------------------------------------
# 6. Real-world example: time measurement
# --------------------------------------
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} executed in {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    print("Finished slow task!")

slow_function()

# --------------------------------------
# 7. Inner concept – functions are first-class citizens
# --------------------------------------
def announce(func):
    print("Decorator loaded:", func.__name__)
    return func

@announce
def simple():
    print("Simple function running")

simple()

# --------------------------------------
# End of lesson 2
# --------------------------------------
