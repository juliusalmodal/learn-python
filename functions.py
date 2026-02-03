# functions.py - Functions in Python

# Functions are reusable blocks of code that perform specific tasks.

# 1. Defining a Function
def greet(name):
    """This function greets the person passed in as a parameter."""
    return f"Hello, {name}!"

# Calling a function
message = greet("Alice")
print(message)

# 2. Function with Multiple Parameters
def add_numbers(a, b):
    """Add two numbers and return the result."""
    return a + b

result = add_numbers(5, 3)
print(f"5 + 3 = {result}")

# 3. Default Parameters
def greet_with_default(name, greeting="Hello"):
    """Greet with a default greeting."""
    return f"{greeting}, {name}!"

print(greet_with_default("Bob"))
print(greet_with_default("Bob", "Hi"))

# 4. Keyword Arguments
def describe_person(name, age, city):
    """Describe a person with their details."""
    return f"{name} is {age} years old and lives in {city}."

print(describe_person(name="Alice", age=30, city="New York"))
print(describe_person(city="London", name="Bob", age=25))  # Order doesn't matter

# 5. Variable Number of Arguments
def sum_all(*args):
    """Sum all arguments passed."""
    total = 0
    for num in args:
        total += num
    return total

print(f"Sum of 1,2,3,4: {sum_all(1,2,3,4)}")

# 6. Variable Number of Keyword Arguments
def print_info(**kwargs):
    """Print all keyword arguments."""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30, city="New York")

# 7. Lambda Functions (Anonymous Functions)
square = lambda x: x ** 2
print(f"Square of 5: {square(5)}")

# Using lambda with map
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, numbers))
print(f"Squares: {squares}")

# 8. Recursion
def factorial(n):
    """Calculate factorial recursively."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(f"Factorial of 5: {factorial(5)}")

# 9. Scope
global_var = "I'm global"

def test_scope():
    local_var = "I'm local"
    print(global_var)  # Can access global
    print(local_var)

test_scope()
# print(local_var)  # This would cause an error - local_var not accessible here

print("Functions completed!")