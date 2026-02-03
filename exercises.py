# exercises.py - Python Practice Exercises

# This file contains exercises to practice Python concepts.
# Try to solve them on your own before looking at the solutions.

# Exercise 1: Variables and Basic Operations
# Write a program that asks for your name and age,
# then prints a message saying how old you'll be in 10 years.

# Your code here:

# Exercise 2: Control Flow
# Write a program that checks if a number is even or odd,
# and prints "Even" or "Odd" accordingly.

# Your code here:

# Exercise 3: Loops
# Write a program that prints the first 10 Fibonacci numbers.
# Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34

# Your code here:

# Exercise 4: Functions
# Write a function that takes a list of numbers and returns the average.

# Your code here:

# Exercise 5: Lists
# Write a program that removes duplicates from a list.

# Your code here:

# Exercise 6: Dictionaries
# Write a program that counts the frequency of each word in a sentence.

# Your code here:

# Exercise 7: Classes
# Create a Rectangle class with methods to calculate area and perimeter.

# Your code here:

# Exercise 8: File I/O
# Write a program that reads a text file and counts the number of lines, words, and characters.

# Your code here:

# ============================================================================
# SOLUTIONS - Don't look until you've tried the exercises!
# ============================================================================

print("=" * 50)
print("SOLUTIONS")
print("=" * 50)

# Solution 1: Variables and Basic Operations
print("\n1. Age Calculator:")
name = input("Enter your name: ")
age = int(input("Enter your age: "))
future_age = age + 10
print(f"Hello {name}, in 10 years you'll be {future_age} years old!")

# Solution 2: Control Flow
print("\n2. Even or Odd:")
number = int(input("Enter a number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# Solution 3: Loops
print("\n3. Fibonacci Sequence:")
fib = [0, 1]
for i in range(8):
    next_fib = fib[-1] + fib[-2]
    fib.append(next_fib)
print("First 10 Fibonacci numbers:", fib)

# Solution 4: Functions
print("\n4. Average Function:")
def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

test_list = [1, 2, 3, 4, 5]
print(f"Average of {test_list}: {calculate_average(test_list)}")

# Solution 5: Lists
print("\n5. Remove Duplicates:")
def remove_duplicates(lst):
    return list(set(lst))

original_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = remove_duplicates(original_list)
print(f"Original: {original_list}")
print(f"Unique: {unique_list}")

# Solution 6: Dictionaries
print("\n6. Word Frequency:")
def word_frequency(sentence):
    words = sentence.lower().split()
    freq = {}
    for word in words:
        # Remove punctuation
        word = word.strip('.,!?')
        freq[word] = freq.get(word, 0) + 1
    return freq

test_sentence = "The quick brown fox jumps over the lazy dog. The fox is quick!"
freq_dict = word_frequency(test_sentence)
print(f"Sentence: {test_sentence}")
print("Word frequencies:", freq_dict)

# Solution 7: Classes
print("\n7. Rectangle Class:")
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

rect = Rectangle(5, 3)
print(f"Rectangle {rect.width}x{rect.height}")
print(f"Area: {rect.area()}")
print(f"Perimeter: {rect.perimeter()}")

# Solution 8: File I/O
print("\n8. File Statistics:")
# First, create a sample file
with open('sample_text.txt', 'w') as f:
    f.write("This is a sample text file.\n")
    f.write("It has multiple lines.\n")
    f.write("And some words to count.\n")

def file_statistics(filename):
    with open(filename, 'r') as f:
        content = f.read()

    lines = content.split('\n')
    words = content.split()
    characters = len(content)

    return len(lines), len(words), characters

lines, words, chars = file_statistics('sample_text.txt')
print(f"File: sample_text.txt")
print(f"Lines: {lines}")
print(f"Words: {words}")
print(f"Characters: {chars}")

print("\nExercises completed!")