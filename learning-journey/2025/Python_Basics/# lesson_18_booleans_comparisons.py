# lesson_18_booleans_comparisons.py
# {summary} In this lesson we learn about booleans, comparison operators, and logical operators in Python.

# -----------------------------
# Boolean values
# -----------------------------
is_adult = True
has_id = False

print("is_adult:", is_adult)
print("has_id:", has_id)

# -----------------------------
# Comparison operators
# -----------------------------
a = 10
b = 20

print("a == b:", a == b)   # equal
print("a != b:", a != b)   # not equal
print("a > b:", a > b)     # greater than
print("a < b:", a < b)     # less than
print("a >= 10:", a >= 10) # greater or equal
print("b <= 20:", b <= 20) # less or equal

# -----------------------------
# Logical operators
# -----------------------------
age = 19
has_permission = True

# AND operator
if age >= 18 and has_permission:
    print("You can enter.")
else:
    print("You cannot enter.")

# OR operator
is_weekend = False
holiday = True

if is_weekend or holiday:
    print("You can relax today.")
else:
    print("You need to work.")

# NOT operator
is_raining = False
if not is_raining:
    print("You can go outside.")

# -----------------------------
# Boolean functions
# -----------------------------
print("bool(0):", bool(0))
print("bool(1):", bool(1))
print("bool(''):", bool(''))
print("bool('Python'):", bool('Python'))

# -----------------------------
# Experiment: try your own comparisons
# -----------------------------
x = 15
y = 10

print("x > y and x != y:", x > y and x != y)
print("x < y or y == 10:", x < y or y == 10)
print("not (x == y):", not (x == y))

# -----------------------------
# End of lesson 18
# -----------------------------
