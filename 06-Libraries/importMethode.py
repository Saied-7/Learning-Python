
# ==========================================
# Python Random Library - Import Methods
# ==========================================

# 1. Import the entire random module
import random

print(random.randint(1, 10))
print(random.choice(["Apple", "Mango", "Banana"]))


# 2. Import a specific function
from random import choice

fruits = ["Apple", "Mango", "Banana"]
print(choice(fruits))


# 3. Import multiple specific functions
from random import choice, randint, shuffle, sample

print(choice(fruits))
print(randint(1, 100))

numbers = [1, 2, 3, 4, 5]
shuffle(numbers)
print(numbers)

print(sample(numbers, 2))


# 4. Import all functions (Not recommended)
from random import *

print(randint(1, 10))
print(choice(fruits))


# 5. Import with an alias
from random import randint as ri

print(ri(1, 10))


# ==========================================
# End of Random Library Notes
# ==========================================
