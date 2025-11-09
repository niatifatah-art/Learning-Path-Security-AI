# lesson_19_lists_loops.py
# {summary} In this lesson we combine lists with loops and explore advanced list operations.

# -----------------------------
# Looping through a list
# -----------------------------
fruits = ["apple", "banana", "orange", "mango"]
print("Looping through fruits:")
for fruit in fruits:
    print("-", fruit)

# -----------------------------
# Using range with lists
# -----------------------------
print("Looping using index:")
for i in range(len(fruits)):
    print(f"Index {i}: {fruits[i]}")

# -----------------------------
# Modifying list elements in a loop
# -----------------------------
numbers = [1, 2, 3, 4, 5]
print("Original numbers:", numbers)

for i in range(len(numbers)):
    numbers[i] = numbers[i] * 2  # double each number
print("Doubled numbers:", numbers)

# -----------------------------
# Using list comprehension
# -----------------------------
squared_numbers = [x**2 for x in numbers]
print("Squared numbers (list comprehension):", squared_numbers)

# -----------------------------
# Filtering lists with conditions
# -----------------------------
even_numbers = [x for x in numbers if x % 2 == 0]
print("Even numbers:", even_numbers)

# -----------------------------
# Nested loops with lists
# -----------------------------
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matrix elements:")
for row in matrix:
    for element in row:
        print(element, end=" ")
    print()

# -----------------------------
# Experiment: try your own list operations
# -----------------------------
names = ["Fatah", "Ahmed", "Sara"]
uppercase_names = [name.upper() for name in names]
print("Uppercase names:", uppercase_names)

# -----------------------------
# End of lesson 19
# -----------------------------
