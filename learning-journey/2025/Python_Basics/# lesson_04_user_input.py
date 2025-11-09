# lesson_04_user_input.py
# {summary} In this lesson we learn how to get input from the user.

# -----------------------------
# Get text input from the user
# -----------------------------
name = input("Enter your name: ")
city = input("Enter your city: ")
country = input("Enter your country: ")
print("Hello,", name, "from", city + ",", country)

# -----------------------------
# Get numeric input from the user
# -----------------------------
age = int(input("Enter your age: "))
height = float(input("Enter your height in meters: "))
print(name, "is", age, "years old and", height, "meters tall.")

# -----------------------------
# Combine input data
# -----------------------------
print("Summary:", name, "is", age, "years old,", "lives in", city + ",", country, "and is", height, "meters tall.")

# -----------------------------
# Experiment: ask more questions
# -----------------------------
favorite_food = input("What is your favorite food? ")
hobby = input("What is your hobby? ")
print(name, "likes", favorite_food, "and enjoys", hobby)

# -----------------------------
# End of lesson 4
# -----------------------------
