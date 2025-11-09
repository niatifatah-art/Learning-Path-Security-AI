# lesson_05_arithmetic_operations.py
# {summary} In this lesson we learn about arithmetic operations, order of operations, and how to use them with variables.

# -----------------------------
# Addition
# -----------------------------
a = 10
b = 5
addition = a + b
print(a, "+", b, "=", addition)  # 10 + 5 = 15

# -----------------------------
# Subtraction
# -----------------------------
subtraction = a - b
print(a, "-", b, "=", subtraction)  # 10 - 5 = 5

# -----------------------------
# Multiplication
# -----------------------------
multiplication = a * b
print(a, "*", b, "=", multiplication)  # 10 * 5 = 50

# -----------------------------
# Division
# -----------------------------
division = a / b
print(a, "/", b, "=", division)  # 10 / 5 = 2.0
# Note: division always returns a float

# -----------------------------
# Floor Division
# -----------------------------
floor_division = a // b
print(a, "//", b, "=", floor_division)  # 10 // 5 = 2
# Floor division returns the integer part only

# -----------------------------
# Modulus (remainder)
# -----------------------------
modulus = a % b
print(a, "%", b, "=", modulus)  # 10 % 5 = 0
# Gives the remainder of division

# -----------------------------
# Exponentiation
# -----------------------------
power = a ** b
print(a, "**", b, "=", power)  # 10 ** 5 = 100000

# -----------------------------
# Using variables in calculations
# -----------------------------
age = 19
years_to_30 = 30 - age
double_age = age * 2
half_age = age / 2

print("Age:", age)
print("Years left to reach 30:", years_to_30)
print("Double age:", double_age)
print("Half age:", half_age)

# -----------------------------
# Order of operations
# -----------------------------
x = 2
y = 3
z = 4
result = x + y * z
print("x + y * z =", result)  # 2 + 3*4 = 14

# Using parentheses to change the order
result_with_parentheses = (x + y) * z
print("(x + y) * z =", result_with_parentheses)  # (2+3)*4 = 20

# -----------------------------
# Experiment: try your own calculations
# -----------------------------
num1 = 7
num2 = 3
num3 = 2

result1 = num1 + num2 * num3
result2 = (num1 + num2) * num3
result3 = num1 ** num2
result4 = num1 % num3

print("num1 + num2 * num3 =", result1)
print("(num1 + num2) * num3 =", result2)
print("num1 ** num2 =", result3)
print("num1 % num3 =", result4)

# -----------------------------
# End of lesson 5
# -----------------------------
