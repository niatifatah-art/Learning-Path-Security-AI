# lesson_15_file_handling.py
# {summary} In this lesson we learn how to read from and write to files in Python.

# -----------------------------
# Writing to a file
# -----------------------------
file = open("example.txt", "w")  # "w" mode: write (creates a new file or overwrites)
file.write("Hello, this is the first line.\n")
file.write("This is the second line.\n")
file.close()

# -----------------------------
# Reading from a file
# -----------------------------
file = open("example.txt", "r")  # "r" mode: read
content = file.read()
print("File content:\n", content)
file.close()

# -----------------------------
# Reading line by line
# -----------------------------
file = open("example.txt", "r")
print("Reading line by line:")
for line in file:
    print(line.strip())  # remove newline character
file.close()

# -----------------------------
# Appending to a file
# -----------------------------
file = open("example.txt", "a")  # "a" mode: append
file.write("This line is appended.\n")
file.close()

# -----------------------------
# Using 'with' statement (recommended)
# -----------------------------
with open("example.txt", "r") as file:
    print("Reading with 'with' statement:")
    for line in file:
        print(line.strip())

# -----------------------------
# Experiment: create your own file and write data
# -----------------------------
with open("mydata.txt", "w") as f:
    f.write("Python\n")
    f.write("Programming\n")
    f.write("Lesson 15\n")

with open("mydata.txt", "r") as f:
    print("My file content:")
    print(f.read())

# -----------------------------
# End of lesson 15
# -----------------------------
