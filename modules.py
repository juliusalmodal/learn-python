# modules.py - Modules and Packages in Python

# Modules allow you to organize code into reusable components.

# 1. Importing Standard Library Modules
import math
import random
from datetime import datetime
import os

# Using imported modules
print("Square root of 16:", math.sqrt(16))
print("Random number:", random.randint(1, 10))
print("Current date and time:", datetime.now())
print("Current directory:", os.getcwd())

# 2. Importing with Aliases
# import numpy as np  # This would work if numpy was installed
# import pandas as pd  # This would work if pandas was installed

# 3. From Import
from math import pi, sin, cos
print("Pi:", pi)
print("Sin of 90 degrees:", sin(math.radians(90)))

# 4. Creating Your Own Module
# Let's create a simple module (we'll create calculator.py separately)
# For now, we'll define functions here and show how to import

# Importing from our custom module
from calculator import add, multiply, PI

print("Using custom module:")
print(f"5 + 3 = {add(5, 3)}")
print(f"4 * 6 = {multiply(4, 6)}")
print(f"PI = {PI}")

# 5. Using __name__ for Script vs Module
if __name__ == "__main__":
    print("This file is being run directly.")
else:
    print("This file is being imported as a module.")

# 6. Packages
# Packages are directories containing multiple modules
# We'll create a simple package structure

# 7. Common Standard Library Modules
import sys
print("Python version:", sys.version)

import platform
print("Platform:", platform.system())

# 8. Third-party Modules (would need installation)
# import requests  # For HTTP requests
# import flask     # For web development
# import django    # For web frameworks

# 9. Module Search Path
print("Module search paths:")
for path in sys.path:
    print(f"  {path}")

# 10. Reloading Modules
import importlib
# If you modify a module, you can reload it
# importlib.reload(module_name)

print("Modules completed!")