
# ==========================================
# Python Random Library
# ==========================================

import random

# 1. random.choice()
# Selects one random item from a sequence.
fruits = ["Apple", "Banana", "Mango", "Orange"]
print(random.choice(fruits))


# 2. random.randint()
# Returns a random integer between two numbers (inclusive).
print(random.randint(1, 10))


# 3. random.randrange()
# Returns a random number from a specified range.
print(random.randrange(1, 20, 2))


# 4. random.random()
# Returns a random floating-point number between 0.0 and 1.0.
print(random.random())


# 5. random.uniform()
# Returns a random floating-point number between two values.
print(random.uniform(1.5, 10.5))


# 6. random.shuffle()
# Randomly changes the order of list elements.
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(numbers)


# 7. random.sample()
# Selects multiple unique random items from a sequence.
students = ["Ali", "Rahim", "Karim", "Sakib", "Nabil"]
print(random.sample(students, 3))


# 8. random.choices()
# Selects multiple random items (duplicates are allowed).
colors = ["Red", "Green", "Blue"]
print(random.choices(colors, k=3))


# 9. random.seed()
# Sets a starting value to generate repeatable random results.
random.seed(10)
print(random.randint(1, 100))


# ==========================================
# End of Random Library Notes
# ==========================================
