# lesson_03_data_types.py
# {summary} In this lesson we learn about different data types in Python.

# -----------------------------
# Text (string)
# -----------------------------
name = "Fatah"
city = "Mohmmadia"
country = "Algeria"
print("Name:", name)
print("City:", city)
print("Country:", country)

# -----------------------------
# Numbers
# -----------------------------
age = 19        # integer
height = 1.80   # float
print("Age:", age)
print("Height:", height)

# -----------------------------
# Boolean (True/False)
# -----------------------------
is_student = True
has_pet = False
print("Am I a student?", is_student)
print("Do I have a pet?", has_pet)

# -----------------------------
# Combining different data types
# -----------------------------
print(name, "is", age, "years old, lives in", city + ",", country, "and is", height, "meters tall. Student:", is_student)

# -----------------------------
# Type checking
# -----------------------------
print("Type of name:", type(name))
print("Type of age:", type(age))
print("Type of height:", type(height))
print("Type of is_student:", type(is_student))

# -----------------------------
# Experiment: change values and print again
# -----------------------------
name = "Ahmed"
age = 25
height = 1.75
is_student = False
print(name, "is", age, "years old, height:", height, "meters, Student:", is_student)

# -----------------------------
# End of lesson 3
# -----------------------------
