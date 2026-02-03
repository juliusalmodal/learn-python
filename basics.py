# basics.py - Python Basics

# This file covers the fundamental concepts of Python programming.

# 1. Variables and Data Types
# Variables are used to store data. Python has several built-in data types.

# Integers
age = 25
print("Age:", age, type(age))

# Floats
height = 5.9
print("Height:", height, type(height))

# Strings
name = "Alice"
print("Name:", name, type(name))

# Booleans
is_student = True
print("Is student:", is_student, type(is_student))

# 2. Basic Operators
# Arithmetic operators
a = 10
b = 3
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)

# Comparison operators
print("Equal:", a == b)
print("Not equal:", a != b)
print("Greater than:", a > b)
print("Less than:", a < b)

# Logical operators
x = True
y = False
print("AND:", x and y)
print("OR:", x or y)
print("NOT:", not x)

# 3. Input and Output
# Getting user input
# Uncomment the lines below to try input
# user_name = input("Enter your name: ")
# user_age = int(input("Enter your age: "))
# print(f"Hello {user_name}, you are {user_age} years old!")

# 4. Type Conversion
num_str = "42"
num_int = int(num_str)
num_float = float(num_str)
print("String to int:", num_int, type(num_int))
print("String to float:", num_float, type(num_float))

# 5. Comments
# This is a single-line comment
"""
This is a multi-line comment
or docstring
"""

print("Basics completed!")