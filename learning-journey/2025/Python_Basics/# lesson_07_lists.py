# lesson_07_lists_extended.py
# {summary} In this lesson we learn about lists, accessing elements, and common operations.

# Create lists
numbers = [10, 20, 30, 40, 50]
fruits = ["apple", "banana", "orange"]
mixed = [1, "hello", 3.14, True]

print("Numbers:", numbers)
print("Fruits:", fruits)
print("Mixed list:", mixed)

# Access elements
print("First fruit:", fruits[0])
print("Last number:", numbers[-1])
print("Second element of mixed:", mixed[1])

# Slicing lists
print("First three numbers:", numbers[0:3])
print("All fruits except first:", fruits[1:])

# Add elements
fruits.append("mango")
fruits.insert(1, "kiwi")  # insert at index 1
print("Fruits after adding mango and kiwi:", fruits)

# Remove elements
fruits.remove("banana")
popped = numbers.pop()  # removes last element
print("Fruits after removal:", fruits)
print("Popped number:", popped)

# Check if element exists
print("Is 'apple' in fruits?", "apple" in fruits)

# Length of lists
print("Number of fruits:", len(fruits))
print("Number of numbers:", len(numbers))

# Combine lists
combined = numbers + [60, 70, 80]
print("Combined list:", combined)

# Loop through list
print("Looping through fruits:")
for fruit in fruits:
    print("-", fruit)

# End of lesson 7 extended
