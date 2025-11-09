# lesson_17_string_methods.py
# {summary} In this lesson we learn useful string methods in Python.

# -----------------------------
# Creating strings
# -----------------------------
text = "  hello world  "
print("Original text:", text)

# -----------------------------
# strip() - remove leading and trailing spaces
# -----------------------------
clean_text = text.strip()
print("After strip():", clean_text)

# -----------------------------
# lower() and upper()
# -----------------------------
print("Lowercase:", text.lower())
print("Uppercase:", text.upper())

# -----------------------------
# title() - capitalize first letter of each word
# -----------------------------
print("Title case:", text.title())

# -----------------------------
# replace() - replace substring
# -----------------------------
new_text = text.replace("world", "Python")
print("After replace():", new_text)

# -----------------------------
# split() - split string into a list
# -----------------------------
words = text.split()
print("Split words:", words)

# -----------------------------
# join() - join list into string
# -----------------------------
joined_text = "-".join(words)
print("Joined with '-':", joined_text)

# -----------------------------
# find() and count()
# -----------------------------
index_hello = text.find("hello")
count_l = text.count("l")
print("Index of 'hello':", index_hello)
print("Count of 'l':", count_l)

# -----------------------------
# startswith() and endswith()
# -----------------------------
print("Starts with '  he'? :", text.startswith("  he"))
print("Ends with 'ld  '? :", text.endswith("ld  "))

# -----------------------------
# Experiment: try your own string methods
# -----------------------------
my_string = "Python is fun"
print(my_string.upper())
print(my_string.replace("fun", "awesome"))
print(my_string.split())

# -----------------------------
# End of lesson 17
# -----------------------------
