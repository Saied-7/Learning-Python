
# ==================================================
#                  PYTHON MATH LIBRARY
# ==================================================

# The math module provides mathematical functions
# such as square root, power, factorial, trigonometry,
# logarithms, and mathematical constants.

# 1. Import the entire math module
import math

# Square root
print(math.sqrt(25))  # Output: 5.0

# Power (base raised to exponent)
print(math.pow(2, 3))  # Output: 8.0

# Factorial
print(math.factorial(5))  # Output: 120

# Absolute value
print(math.fabs(-10))  # Output: 10.0

# Ceiling: rounds UP to the nearest integer
print(math.ceil(4.3))  # Output: 5

# Floor: rounds DOWN to the nearest integer
print(math.floor(4.9))  # Output: 4


# ==================================================
# 2. Import Specific Functions
# ==================================================

from math import sqrt, pow, factorial

print(sqrt(36))       # Output: 6.0
print(pow(3, 2))      # Output: 9.0
print(factorial(4))   # Output: 24


# ==================================================
# 3. Import Multiple Functions
# ==================================================

from math import ceil, floor, fabs, gcd, lcm

print(ceil(5.2))       # Output: 6
print(floor(5.8))      # Output: 5
print(fabs(-15))       # Output: 15.0

# Greatest Common Divisor
print(gcd(12, 18))     # Output: 6

# Least Common Multiple
print(lcm(4, 6))       # Output: 12


# ==================================================
# 4. Mathematical Constants
# ==================================================

from math import pi, e, tau

# Pi value (approximately 3.14159)
print(pi)

# Euler's number (approximately 2.71828)
print(e)

# Tau value (approximately 6.28318)
print(tau)


# ==================================================
# 5. Trigonometric Functions
# ==================================================

from math import sin, cos, tan, radians

# Convert degrees into radians before calculation.
angle = radians(30)

print(sin(angle))
print(cos(angle))
print(tan(angle))


# ==================================================
# 6. Logarithmic Functions
# ==================================================

from math import log, log10, log2

# Natural logarithm (base e)
print(log(10))

# Logarithm with base 10
print(log10(100))  # Output: 2.0

# Logarithm with base 2
print(log2(8))     # Output: 3.0


# ==================================================
# 7. Import with an Alias
# ==================================================

import math as m

print(m.sqrt(64))
print(m.pi)


# ==================================================
# 8. Import All Functions (Not Recommended)
# ==================================================

from math import *

print(sqrt(49))
print(factorial(5))


# ==================================================
#              END OF MATH LIBRARY
# ==================================================
