# file_io.py - File Input/Output in Python

# Python provides built-in functions for reading from and writing to files.

# 1. Writing to a File
# Open file in write mode ('w')
with open('example.txt', 'w') as file:
    file.write("Hello, World!\n")
    file.write("This is a test file.\n")
    file.write("Python file I/O is easy.\n")

print("File written successfully.")

# 2. Reading from a File
# Open file in read mode ('r')
with open('example.txt', 'r') as file:
    content = file.read()
    print("File content:")
    print(content)

# 3. Reading Line by Line
print("Reading line by line:")
with open('example.txt', 'r') as file:
    for line in file:
        print(line.strip())  # strip() removes newline characters

# 4. Appending to a File
# Open file in append mode ('a')
with open('example.txt', 'a') as file:
    file.write("This line was appended.\n")

print("Line appended.")

# 5. Working with CSV Files
import csv

# Writing CSV
with open('data.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Name', 'Age', 'City'])
    writer.writerow(['Alice', 30, 'New York'])
    writer.writerow(['Bob', 25, 'London'])
    writer.writerow(['Charlie', 35, 'Paris'])

print("CSV file written.")

# Reading CSV
print("Reading CSV:")
with open('data.csv', 'r') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)

# 6. Working with JSON
import json

# Writing JSON
data = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "hobbies": ["reading", "coding", "hiking"]
}

with open('data.json', 'w') as jsonfile:
    json.dump(data, jsonfile, indent=4)

print("JSON file written.")

# Reading JSON
with open('data.json', 'r') as jsonfile:
    loaded_data = json.load(jsonfile)
    print("Loaded JSON:")
    print(loaded_data)

# 7. Exception Handling with Files
try:
    with open('nonexistent.txt', 'r') as file:
        content = file.read()
except FileNotFoundError:
    print("File not found. Creating it...")
    with open('nonexistent.txt', 'w') as file:
        file.write("This file was created because it didn't exist.\n")

# 8. Using os module for file operations
import os

# Check if file exists
if os.path.exists('example.txt'):
    print("example.txt exists")

# Get file size
file_size = os.path.getsize('example.txt')
print(f"File size: {file_size} bytes")

# List files in current directory
files = os.listdir('.')
print("Files in current directory:")
for file in files:
    if file.endswith('.txt') or file.endswith('.csv') or file.endswith('.json'):
        print(f"  {file}")

# 9. Binary Files
# Writing binary data
with open('binary.dat', 'wb') as file:
    data = bytes([1, 2, 3, 4, 5])
    file.write(data)

print("Binary file written.")

# Reading binary data
with open('binary.dat', 'rb') as file:
    binary_data = file.read()
    print("Binary data:", list(binary_data))

print("File I/O completed!")