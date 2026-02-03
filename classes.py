# classes.py - Object-Oriented Programming in Python

# Classes allow you to create your own data types with methods and attributes.

# 1. Defining a Class
class Dog:
    """A simple Dog class."""

    # Class attribute (shared by all instances)
    species = "Canis familiaris"

    # Constructor (initializer)
    def __init__(self, name, age):
        # Instance attributes
        self.name = name
        self.age = age

    # Instance method
    def bark(self):
        return f"{self.name} says woof!"

    # Another instance method
    def get_age(self):
        return f"{self.name} is {self.age} years old."

# Creating instances (objects)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(dog1.bark())
print(dog2.get_age())
print(f"Species: {Dog.species}")

# 2. Inheritance
class WorkingDog(Dog):
    """A working dog that inherits from Dog."""

    def __init__(self, name, age, job):
        # Call parent constructor
        super().__init__(name, age)
        self.job = job

    # Override bark method
    def bark(self):
        return f"{self.name} says woof! (I'm a {self.job})"

    # New method
    def work(self):
        return f"{self.name} is working as a {self.job}."

working_dog = WorkingDog("Rex", 4, "police dog")
print(working_dog.bark())
print(working_dog.work())

# 3. Encapsulation
class BankAccount:
    """A bank account with private attributes."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposited ${amount}. New balance: ${self.__balance}"
        return "Invalid deposit amount."

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return f"Withdrew ${amount}. New balance: ${self.__balance}"
        return "Invalid withdrawal amount."

    def get_balance(self):
        return f"Balance: ${self.__balance}"

account = BankAccount("Alice", 1000)
print(account.get_balance())
print(account.deposit(500))
print(account.withdraw(200))
# print(account.__balance)  # This would cause an error - private attribute

# 4. Class Methods and Static Methods
class MathUtils:
    """Utility class for mathematical operations."""

    @staticmethod
    def add(a, b):
        """Static method - doesn't need instance."""
        return a + b

    @classmethod
    def description(cls):
        """Class method - works on the class."""
        return f"This is the {cls.__name__} class."

print("2 + 3 =", MathUtils.add(2, 3))
print(MathUtils.description())

# 5. Properties
class Circle:
    """A circle with radius property."""

    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        """Getter for radius."""
        return self._radius

    @radius.setter
    def radius(self, value):
        """Setter for radius."""
        if value > 0:
            self._radius = value
        else:
            raise ValueError("Radius must be positive.")

    @property
    def area(self):
        """Computed property."""
        return 3.14159 * self._radius ** 2

circle = Circle(5)
print(f"Radius: {circle.radius}")
print(f"Area: {circle.area}")

circle.radius = 10
print(f"New radius: {circle.radius}")
print(f"New area: {circle.area}")

# 6. Special Methods (Dunder Methods)
class Book:
    """A book class with special methods."""

    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        """String representation."""
        return f"'{self.title}' by {self.author}"

    def __eq__(self, other):
        """Equality comparison."""
        if isinstance(other, Book):
            return self.title == other.title and self.author == other.author
        return False

book1 = Book("1984", "George Orwell")
book2 = Book("1984", "George Orwell")
book3 = Book("Brave New World", "Aldous Huxley")

print(book1)  # Uses __str__
print(book1 == book2)  # Uses __eq__
print(book1 == book3)

print("Classes completed!")