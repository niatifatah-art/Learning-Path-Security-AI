# lesson_25_classes_objects.py
# {summary} In this lesson we learn about Object-Oriented Programming (OOP), classes, and objects in Python.

# -----------------------------
# What is a class?
# -----------------------------
# A class is a blueprint for creating objects.
# An object is an instance of a class with its own data and behavior.

# -----------------------------
# Defining a simple class
# -----------------------------
class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def greet(self):
        print(f"Hello, my name is {self.name}. I am {self.age} years old and I live in {self.city}.")

# -----------------------------
# Creating objects
# -----------------------------
person1 = Person("Fatah", 19, "Mohmmadia")
person2 = Person("Sara", 20, "Algiers")

person1.greet()
person2.greet()

# -----------------------------
# Adding methods to the class
# -----------------------------
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def show_info(self):
        print(f"Student: {self.name}, Grade: {self.grade}")

    def update_grade(self, new_grade):
        self.grade = new_grade
        print(f"{self.name}'s grade updated to {self.grade}")

student1 = Student("Ahmed", 85)
student1.show_info()
student1.update_grade(90)

# -----------------------------
# Class with default attributes
# -----------------------------
class Car:
    def __init__(self, brand, model, year=2025):
        self.brand = brand
        self.model = model
        self.year = year
        self.speed = 0

    def accelerate(self):
        self.speed += 10
        print(f"{self.brand} {self.model} is now going {self.speed} km/h")

    def brake(self):
        self.speed -= 5
        if self.speed < 0:
            self.speed = 0
        print(f"{self.brand} {self.model} slowed down to {self.speed} km/h")

car1 = Car("Tesla", "Model S")
car1.accelerate()
car1.accelerate()
car1.brake()

# -----------------------------
# Inheritance (classes that extend other classes)
# -----------------------------
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound.")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} says: Woof!")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} says: Meow!")

dog = Dog("Buddy")
cat = Cat("Milo")

dog.speak()
cat.speak()

# -----------------------------
# Special methods (__str__, __len__, etc.)
# -----------------------------
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return f"Book: {self.title} ({self.pages} pages)"

    def __len__(self):
        return self.pages

my_book = Book("Python Journey", 250)
print(my_book)
print("Number of pages:", len(my_book))

# -----------------------------
# End of lesson 25 
# -----------------------------
