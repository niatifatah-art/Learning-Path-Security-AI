# lesson_20_dictionaries_basics.py
# {summary} In this lesson we learn how to use dictionaries in Python.

# -----------------------------
# Creating a dictionary
# -----------------------------
person = {
    "name": "Fatah",
    "age": 19,
    "city": "Mohmmadia",
    "country": "Algeria"
}

print("Person dictionary:", person)

# -----------------------------
# Accessing values
# -----------------------------
print("Name:", person["name"])
print("Age:", person["age"])

# Using get() method
print("City (with get):", person.get("city"))

# -----------------------------
# Adding new key-value pairs
# -----------------------------
person["height"] = 180
person["hobby"] = "programming"
print("Updated dictionary:", person)

# -----------------------------
# Updating existing values
# -----------------------------
person["age"] = 20
print("Updated age:", person["age"])

# -----------------------------
# Removing items
# -----------------------------
del person["city"]
removed_hobby = person.pop("hobby")
print("Removed hobby:", removed_hobby)
print("Dictionary after deletion:", person)

# -----------------------------
# Looping through a dictionary
# -----------------------------
print("\nKeys:")
for key in person.keys():
    print("-", key)

print("\nValues:")
for value in person.values():
    print("-", value)

print("\nItems (key and value):")
for key, value in person.items():
    print(f"{key}: {value}")

# -----------------------------
# Nested dictionaries
# -----------------------------
students = {
    "student1": {"name": "Sara", "age": 18},
    "student2": {"name": "Ahmed", "age": 20}
}

print("\nNested dictionaries:")
for key, data in students.items():
    print(f"{key} => Name: {data['name']}, Age: {data['age']}")

# -----------------------------
# Experiment: create your own dictionary
# -----------------------------
my_info = {
    "name": "Fatah",
    "skills": ["Python", "Cybersecurity", "AI"],
    "goals": {"short_term": "finish course", "long_term": "become expert"}
}

print("\nMy info dictionary:")
print(my_info)

# -----------------------------
# End of lesson 20
# -----------------------------
