# lesson_07_file_handling.py
# {summary} In this lesson, we learn how to create, read, write, and manage files in Python safely and efficiently.

# --------------------------------------
# 1. Opening a file
# --------------------------------------
# Python provides the built-in open() function.
# Syntax: open(filename, mode)
# Common modes:
# 'r' - read
# 'w' - write (overwrite)
# 'a' - append
# 'x' - create (error if exists)
# 'b' - binary mode
# 't' - text mode (default)

# Example: writing to a file
file = open("notes.txt", "w")
file.write("Hello from Python!\n")
file.write("This file was created using Python.\n")
file.close()
print("File written successfully!")

# --------------------------------------
# 2. Reading from a file
# --------------------------------------
file = open("notes.txt", "r")
content = file.read()  # reads the entire file
print("\n--- File Content ---")
print(content)
file.close()

# --------------------------------------
# 3. Reading line by line
# --------------------------------------
file = open("notes.txt", "r")
print("\n--- Reading line by line ---")
for line in file:
    print(line.strip())
file.close()

# --------------------------------------
# 4. Using 'with' (context manager)
# --------------------------------------
# Automatically closes the file for you.
with open("notes.txt", "a") as f:
    f.write("Adding a new line safely!\n")
print("\nAppended text safely using 'with'.")

# --------------------------------------
# 5. Reading only parts of a file
# --------------------------------------
with open("notes.txt", "r") as f:
    print("\nFirst 10 characters:")
    print(f.read(10))  # reads first 10 characters

# --------------------------------------
# 6. Checking if file exists
# --------------------------------------
import os

if os.path.exists("notes.txt"):
    print("\n✅ File 'notes.txt' exists!")
else:
    print("❌ File not found!")

# --------------------------------------
# 7. Deleting a file
# --------------------------------------
# os.remove("notes.txt")  # Uncomment to delete file
# print("File deleted successfully!")

# --------------------------------------
# 8. Writing lists or data into files
# --------------------------------------
lines = ["Python is fun!\n", "File handling is easy!\n", "Fatah is learning!\n"]

with open("learning.txt", "w") as f:
    f.writelines(lines)

print("\nWritten multiple lines successfully.")

# --------------------------------------
# 9. Reading all lines as a list
# --------------------------------------
with open("learning.txt", "r") as f:
    all_lines = f.readlines()

print("\nList of lines read from file:")
print(all_lines)

# --------------------------------------
# 10. Practice mini task
# --------------------------------------
# Write a short note and read it back.

with open("fatah_note.txt", "w") as f:
    f.write("My name is Fatah.\n")
    f.write("I am 19 years old.\n")
    f.write("I live in Mohmmadia, Algeria.\n")

with open("fatah_note.txt", "r") as f:
    print("\nYour personal note content:")
    print(f.read())

# --------------------------------------
# End of lesson 7
# --------------------------------------
