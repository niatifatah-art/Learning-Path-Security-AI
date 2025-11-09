# lesson_09_dictionaries.py
# {summary} In this lesson we learn about dictionaries and how to use them in Python.

# -----------------------------
# Creating dictionaries
# -----------------------------
person = {
    "name": "Fatah",
    "age": 19,
    "city": "Mohmmadia",
    "country": "Algeria"
}

print("Person dictionary:", person)

# -----------------------------
# Accessing values by keys
# -----------------------------
print("Name:", person["name"])
print("Age:", person["age"])
print("City:", person["city"])
print("Country:", person["country"])

# -----------------------------
# Adding new key-value pairs
# -----------------------------
person["height"] = 1.80
person["is_student"] = True
print("Updated dictionary:", person)

# -----------------------------
# Modifying values
# -----------------------------
person["age"] = 20
print("Modified age:", person["age"])

# -----------------------------
# Removing items
# -----------------------------
del person["is_student"]
print("After removing 'is_student':", person)

# -----------------------------
# Dictionary keys, values, and items
# -----------------------------
print("Keys:", person.keys())
print("Values:", person.values())
print("Items:", person.items())

# -----------------------------
# Looping through dictionaries
# -----------------------------
print("Looping through keys:")
for key in person:
    print(key, "->", person[key])

print("Looping through items:")
for key, value in person.items():
    print(key, "->", value)

# -----------------------------
# Nested dictionaries
# -----------------------------
students = {
    "student1": {"name": "Ahmed", "age": 21},
    "student2": {"name": "Sara", "age": 20}
}

print("Nested dictionary:", students)
print("Student1's name:", students["student1"]["name"])

# -----------------------------
# Experiment: create your own dictionary
# -----------------------------
car = {
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2025,
    "electric": False
}
print("My car dictionary:", car)

# -----------------------------
# End of lesson 9
# -----------------------------
