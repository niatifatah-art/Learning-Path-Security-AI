# lesson_03_generators.py
# {summary} In this lesson we explore iterators and generators, how they work, and why they are memory-efficient.

# --------------------------------------
# 1. Understanding Iterators
# --------------------------------------
# An iterator is an object that allows you to iterate (loop) over data one element at a time.

numbers = [10, 20, 30]
iterator = iter(numbers)  # create an iterator from a list

print(next(iterator))  # 10
print(next(iterator))  # 20
print(next(iterator))  # 30
# print(next(iterator))  # Uncomment → StopIteration error (no more items)

# --------------------------------------
# 2. Creating your own iterator class
# --------------------------------------
class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self  # the object is its own iterator

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value

print("\nCountdown:")
for num in CountDown(5):
    print(num, end=" ")

# --------------------------------------
# 3. Introducing Generators
# --------------------------------------
# A generator is a simpler way to create an iterator using 'yield' instead of 'return'.

def count_up_to(n):
    num = 1
    while num <= n:
        yield num
        num += 1

print("\n\nCounting up to 5:")
for number in count_up_to(5):
    print(number, end=" ")

# --------------------------------------
# 4. Generator expressions (short syntax)
# --------------------------------------
# Similar to list comprehension, but uses parentheses () instead of []

squares = (x ** 2 for x in range(5))
print("\n\nSquares using generator expression:")
for s in squares:
    print(s, end=" ")

# --------------------------------------
# 5. Comparing lists vs generators in memory
# --------------------------------------
import sys

nums_list = [x for x in range(1000)]
nums_gen = (x for x in range(1000))

print("\n\nMemory usage:")
print("List:", sys.getsizeof(nums_list), "bytes")
print("Generator:", sys.getsizeof(nums_gen), "bytes")

# --------------------------------------
# 6. Chaining generators
# --------------------------------------
def even_numbers(n):
    for i in range(n):
        if i % 2 == 0:
            yield i

def squared_numbers(numbers):
    for n in numbers:
        yield n ** 2

print("\nEven numbers squared:")
for num in squared_numbers(even_numbers(10)):
    print(num, end=" ")

# --------------------------------------
# 7. Infinite generators (careful!)
# --------------------------------------
def infinite_counter(start=0):
    while True:
        yield start
        start += 1

# Example usage with limit
print("\n\nFirst 5 from infinite counter:")
counter = infinite_counter()
for _ in range(5):
    print(next(counter), end=" ")

# --------------------------------------
# End of lesson 3
# --------------------------------------
