# lesson_08_tuples.py
# {summary} In this lesson we learn about tuples and how they differ from lists.

# -----------------------------
# Creating tuples
# -----------------------------
numbers = (10, 20, 30, 40, 50)
fruits = ("apple", "banana", "orange")

print("Numbers tuple:", numbers)
print("Fruits tuple:", fruits)

# -----------------------------
# Accessing elements
# -----------------------------
print("First fruit:", fruits[0])
print("Last number:", numbers[-1])

# -----------------------------
# Slicing tuples
# -----------------------------
print("First three numbers:", numbers[0:3])
print("All fruits except first:", fruits[1:])

# -----------------------------
# Tuples are immutable
# -----------------------------
# numbers[0] = 100  # This will give an error
# fruits.append("mango")  # This will give an error

# -----------------------------
# Length of a tuple
# -----------------------------
print("Number of numbers:", len(numbers))
print("Number of fruits:", len(fruits))

# -----------------------------
# Looping through tuples
# -----------------------------
print("Looping through fruits:")
for fruit in fruits:
    print("-", fruit)

# -----------------------------
# Combining tuples
# -----------------------------
combined = numbers + (60, 70, 80)
print("Combined tuple:", combined)

# -----------------------------
# Converting between lists and tuples
# -----------------------------
numbers_list = list(numbers)
numbers_list.append(100)
print("Converted to list and added 100:", numbers_list)

new_tuple = tuple(numbers_list)
print("Converted back to tuple:", new_tuple)

# -----------------------------
# Experiment: create your own tuple
# -----------------------------
my_tuple = ("Python", "Java", 3.14, True)
print("My custom tuple:", my_tuple)

# -----------------------------
# End of lesson 8
# -----------------------------
