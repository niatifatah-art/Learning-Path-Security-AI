# lesson_10_conditionals.py
# {summary} In this lesson we learn about conditional statements (if, elif, else) in Python.

# -----------------------------
# Simple if statement
# -----------------------------
age = 19
if age >= 18:
    print("You are an adult.")
    
# -----------------------------
# If-else statement
# -----------------------------
height = 1.80
if height >= 1.75:
    print("You are tall.")
else:
    print("You are short.")

# -----------------------------
# If-elif-else statement
# -----------------------------
score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: D or F")

# -----------------------------
# Using logical operators
# -----------------------------
age = 20
has_id = True

if age >= 18 and has_id:
    print("You can enter the club.")
else:
    print("You cannot enter the club.")

# Using 'or'
is_weekend = False
holiday = True

if is_weekend or holiday:
    print("You can relax today.")
else:
    print("You need to work today.")

# -----------------------------
# Nested conditionals
# -----------------------------
temperature = 30

if temperature > 25:
    if temperature > 35:
        print("It's extremely hot!")
    else:
        print("It's warm outside.")
else:
    print("It's cool outside.")

# -----------------------------
# Experiment: try your own conditions
# -----------------------------
my_age = int(input("Enter your age: "))
if my_age < 13:
    print("You are a child.")
elif my_age < 20:
    print("You are a teenager.")
else:
    print("You are an adult.")

# -----------------------------
# End of lesson 10
# -----------------------------
