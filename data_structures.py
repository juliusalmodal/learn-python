# data_structures.py - Data Structures in Python

# Python has several built-in data structures for storing collections of data.

# 1. Lists
# Lists are mutable, ordered collections
fruits = ["apple", "banana", "cherry"]
print("Fruits:", fruits)

# Accessing elements
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

# Modifying lists
fruits.append("orange")
print("After append:", fruits)

fruits.insert(1, "grape")
print("After insert:", fruits)

fruits.remove("banana")
print("After remove:", fruits)

# Slicing
print("First two:", fruits[:2])
print("Last two:", fruits[-2:])

# List methods
numbers = [3, 1, 4, 1, 5]
numbers.sort()
print("Sorted:", numbers)

numbers.reverse()
print("Reversed:", numbers)

# 2. Tuples
# Tuples are immutable, ordered collections
coordinates = (10, 20)
print("Coordinates:", coordinates)

# Accessing tuple elements
print("X:", coordinates[0])
print("Y:", coordinates[1])

# Tuples can be used for multiple assignment
x, y = coordinates
print(f"x={x}, y={y}")

# 3. Dictionaries
# Dictionaries store key-value pairs
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
print("Person:", person)

# Accessing values
print("Name:", person["name"])
print("Age:", person.get("age"))

# Modifying dictionaries
person["email"] = "alice@example.com"
print("After adding email:", person)

person["age"] = 31
print("After updating age:", person)

# Dictionary methods
print("Keys:", list(person.keys()))
print("Values:", list(person.values()))
print("Items:", list(person.items()))

# 4. Sets
# Sets are unordered collections of unique elements
unique_numbers = {1, 2, 3, 2, 1}
print("Set:", unique_numbers)  # Duplicates removed

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference:", set1 - set2)

# Modifying sets
set1.add(7)
print("After add:", set1)

set1.remove(2)
print("After remove:", set1)

# 5. List Comprehensions with Data Structures
# Create a list of squares
squares = [x**2 for x in range(10)]
print("Squares:", squares)

# Dictionary comprehension
square_dict = {x: x**2 for x in range(5)}
print("Square dict:", square_dict)

# Set comprehension
even_squares = {x**2 for x in range(10) if x**2 % 2 == 0}
print("Even squares set:", even_squares)

# 6. Nested Data Structures
students = [
    {"name": "Alice", "grades": [85, 90, 88]},
    {"name": "Bob", "grades": [78, 82, 80]},
    {"name": "Charlie", "grades": [92, 88, 95]}
]

print("Students:", students)

# Accessing nested data
for student in students:
    name = student["name"]
    avg_grade = sum(student["grades"]) / len(student["grades"])
    print(f"{name}'s average grade: {avg_grade:.2f}")

print("Data structures completed!")