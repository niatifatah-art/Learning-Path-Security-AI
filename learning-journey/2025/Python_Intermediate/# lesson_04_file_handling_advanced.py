# lesson_04_file_handling_advanced.py
# {summary} In this lesson we explore advanced file handling techniques in Python: reading, writing, appending, context managers, CSV, and JSON.

import os
import json
import csv

# --------------------------------------
# 1. Writing to a text file
# --------------------------------------
file_path = "example.txt"

with open(file_path, "w") as file:
    file.write("Hello, this is Fatah.\n")
    file.write("Learning advanced file handling.\n")

print("File created and written successfully!")

# --------------------------------------
# 2. Reading from a text file
# --------------------------------------
with open(file_path, "r") as file:
    content = file.read()
    print("\nFile content:")
    print(content)

# --------------------------------------
# 3. Appending to a file
# --------------------------------------
with open(file_path, "a") as file:
    file.write("Appending new line!\n")

print("Appended new data successfully!")

# --------------------------------------
# 4. Reading line by line
# --------------------------------------
with open(file_path, "r") as file:
    print("\nReading line by line:")
    for line in file:
        print(line.strip())

# --------------------------------------
# 5. Using os module to check and manage files
# --------------------------------------
if os.path.exists(file_path):
    size = os.path.getsize(file_path)
    print(f"\nFile '{file_path}' exists, size: {size} bytes")
else:
    print("File does not exist!")

# --------------------------------------
# 6. Working with CSV files
# --------------------------------------
csv_file = "students.csv"

# Writing CSV file
with open(csv_file, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age", "Country"])
    writer.writerow(["Fatah", 19, "Algeria"])
    writer.writerow(["Sara", 20, "Morocco"])
    writer.writerow(["Ali", 18, "Tunisia"])

# Reading CSV file
print("\nReading CSV file:")
with open(csv_file, "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# --------------------------------------
# 7. Working with JSON files
# --------------------------------------
json_file = "data.json"
data = {
    "name": "Fatah",
    "age": 19,
    "skills": ["Python", "Git", "Cybersecurity"],
    "city": "Mohmmadia"
}

# Writing JSON
with open(json_file, "w") as file:
    json.dump(data, file, indent=4)

# Reading JSON
with open(json_file, "r") as file:
    loaded_data = json.load(file)
    print("\nLoaded JSON data:")
    print(loaded_data)

# Accessing specific values
print("Name:", loaded_data["name"])
print("Skills:", ", ".join(loaded_data["skills"]))

# --------------------------------------
# 8. Context managers – custom example
# --------------------------------------
class FileLogger:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.file = open(self.filename, "a")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()

# Using custom context manager
with FileLogger("log.txt") as log:
    log.write("Custom context manager example by Fatah.\n")

print("\nCustom context manager used successfully!")

# --------------------------------------
# End of lesson 4
# --------------------------------------
