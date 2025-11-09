# lesson_11_loops.py
# {summary} In this lesson we learn about loops: for and while in Python.

# -----------------------------
# For loop over a list
# -----------------------------
fruits = ["apple", "banana", "orange"]
print("Looping through fruits using for:")
for fruit in fruits:
    print("-", fruit)

# -----------------------------
# For loop with range()
# -----------------------------
print("Numbers from 0 to 4:")
for i in range(5):
    print(i)

print("Numbers from 1 to 5:")
for i in range(1, 6):
    print(i)

print("Even numbers from 2 to 10:")
for i in range(2, 11, 2):
    print(i)

# -----------------------------
# While loop
# -----------------------------
count = 0
print("Counting using while loop:")
while count < 5:
    print(count)
    count += 1  # increment to avoid infinite loop

# -----------------------------
# Break and continue
# -----------------------------
print("Break example:")
for i in range(10):
    if i == 5:
        print("Breaking at", i)
        break
    print(i)

print("Continue example:")
for i in range(5):
    if i == 2:
        print("Skipping", i)
        continue
    print(i)

# -----------------------------
# Nested loops
# -----------------------------
print("Nested loops example:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"i={i}, j={j}")

# -----------------------------
# Experiment: create your own loops
# -----------------------------
my_list = ["Python", "Java", "C++"]
for language in my_list:
    print(f"I want to learn {language}!")

# -----------------------------
# End of lesson 11
# -----------------------------
