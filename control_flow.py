# control_flow.py - Control Flow in Python

# Control flow statements allow you to control the execution of code based on conditions.

# 1. If Statements
age = 18

if age >= 18:
    print("You are an adult.")
elif age >= 13:
    print("You are a teenager.")
else:
    print("You are a child.")

# 2. For Loops
# Iterating over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")

# Iterating with range
for i in range(5):
    print(f"Count: {i}")

# Iterating over a string
word = "Python"
for letter in word:
    print(letter)

# 3. While Loops
count = 0
while count < 5:
    print(f"While count: {count}")
    count += 1

# 4. Break and Continue
# Break exits the loop
for i in range(10):
    if i == 5:
        break
    print(f"Break example: {i}")

# Continue skips the current iteration
for i in range(10):
    if i % 2 == 0:
        continue
    print(f"Odd number: {i}")

# 5. Nested Loops
for i in range(3):
    for j in range(2):
        print(f"Nested: i={i}, j={j}")

# 6. List Comprehensions (advanced control flow)
# Create a list of squares
squares = [x**2 for x in range(10)]
print("Squares:", squares)

# Filter even numbers
evens = [x for x in range(10) if x % 2 == 0]
print("Evens:", evens)

print("Control flow completed!")