# lesson_06_strings.py
# {summary} In this lesson we learn about strings and how to manipulate them in Python.

# -----------------------------
# Creating strings
# -----------------------------
name = "Fatah"
city = "Mohmmadia"
country = "Algeria"
greeting = "Hello"

print("Name:", name)
print("City:", city)
print("Country:", country)
print("Greeting:", greeting)

# -----------------------------
# String concatenation (joining strings)
# -----------------------------
full_greeting = greeting + ", " + name + "!"
print(full_greeting)  # Hello, Fatah!

# -----------------------------
# String repetition
# -----------------------------
laugh = "Ha" * 3
print("Laugh:", laugh)  # HaHaHa

# -----------------------------
# Accessing individual characters (indexing)
# -----------------------------
first_letter = name[0]
last_letter = name[-1]
print("First letter of name:", first_letter)
print("Last letter of name:", last_letter)

# -----------------------------
# Slicing strings
# -----------------------------
first_three_letters = name[0:3]
print("First three letters of name:", first_three_letters)

# -----------------------------
# Changing case
# -----------------------------
print("Uppercase:", name.upper())
print("Lowercase:", name.lower())
print("Title case:", name.title())

# -----------------------------
# String length
# -----------------------------
length_of_name = len(name)
print("Length of name:", length_of_name)

# -----------------------------
# Combining strings with numbers
# -----------------------------
age = 19
height = 1.80
print(name + " is " + str(age) + " years old and " + str(height) + " meters tall.")

# Using f-strings (recommended)
print(f"{name} is {age} years old, lives in {city}, {country}, and is {height} meters tall.")

# -----------------------------
# Experiment: try your own strings
# -----------------------------
favorite_food = "pizza"
hobby = "programming"
print(f"{name} likes {favorite_food} and enjoys {hobby}.")

# -----------------------------
# End of lesson 6
# -----------------------------
