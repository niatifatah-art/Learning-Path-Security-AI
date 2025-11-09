# lesson_16_lists_methods.py
# {summary} In this lesson we explore useful list methods in Python.

# -----------------------------
# Creating a list
# -----------------------------
numbers = [10, 20, 30, 40, 50]
print("Original list:", numbers)

# -----------------------------
# append() - add element at the end
# -----------------------------
numbers.append(60)
print("After append(60):", numbers)

# -----------------------------
# insert() - add element at a specific index
# -----------------------------
numbers.insert(2, 25)  # insert 25 at index 2
print("After insert(2, 25):", numbers)

# -----------------------------
# remove() - remove first occurrence of value
# -----------------------------
numbers.remove(40)
print("After remove(40):", numbers)

# -----------------------------
# pop() - remove element by index (default last)
# -----------------------------
popped_value = numbers.pop()  # removes last element
print("After pop():", numbers)
print("Popped value:", popped_value)

# -----------------------------
# index() - find index of a value
# -----------------------------
index_of_25 = numbers.index(25)
print("Index of 25:", index_of_25)

# -----------------------------
# count() - count occurrences of a value
# -----------------------------
numbers.append(25)
count_25 = numbers.count(25)
print("Count of 25:", count_25)

# -----------------------------
# sort() and reverse()
# -----------------------------
numbers.sort()
print("Sorted list:", numbers)
numbers.reverse()
print("Reversed list:", numbers)

# -----------------------------
# copy() - create a copy of the list
# -----------------------------
numbers_copy = numbers.copy()
print("Copy of list:", numbers_copy)

# -----------------------------
# clear() - remove all elements
# -----------------------------
numbers_copy.clear()
print("After clear():", numbers_copy)

# -----------------------------
# Experiment: try your own list methods
# -----------------------------
fruits = ["apple", "banana", "orange"]
fruits.append("mango")
fruits.remove("banana")
fruits.sort()
print("Fruits after methods:", fruits)

# -----------------------------
# End of lesson 16
# -----------------------------
