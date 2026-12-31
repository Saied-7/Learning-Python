
# ==================================================
#             PYTHON STATISTICS LIBRARY
# ==================================================

# The statistics module provides mathematical
# functions for calculating statistical values.

# 1. Import the entire statistics module
import statistics

numbers = [10, 20, 30, 40, 50]

# Calculate the average value.
print(statistics.mean(numbers))

# Find the middle value.
print(statistics.median(numbers))

# Find the most frequently occurring value.
print(statistics.mode([10, 20, 20, 30, 40]))


# ==================================================
# 2. Import Specific Functions
# ==================================================

from statistics import mean, median, mode

numbers = [10, 20, 30, 40, 50]

print(mean(numbers))
print(median(numbers))
print(mode([10, 20, 20, 30, 40]))


# ==================================================
# 3. Import Multiple Functions
# ==================================================

from statistics import mean, median, mode, multimode

numbers = [10, 20, 20, 30, 30, 40]

# Returns the arithmetic average.
print("Mean:", mean(numbers))

# Returns the middle value.
print("Median:", median(numbers))

# Returns the most frequent value.
print("Mode:", mode(numbers))

# Returns all values with the highest frequency.
print("Multimode:", multimode(numbers))


# ==================================================
# 4. Variance and Standard Deviation
# ==================================================

from statistics import variance, stdev, pvariance, pstdev

data = [10, 20, 30, 40, 50]

# Sample variance.
print("Variance:", variance(data))

# Sample standard deviation.
print("Standard Deviation:", stdev(data))

# Population variance.
print("Population Variance:", pvariance(data))

# Population standard deviation.
print("Population Standard Deviation:", pstdev(data))


# ==================================================
# 5. Import with an Alias
# ==================================================

import statistics as stats

numbers = [10, 20, 30, 40, 50]

print(stats.mean(numbers))
print(stats.median(numbers))


# ==================================================
# 6. Import All Functions (Not Recommended)
# ==================================================

from statistics import *

numbers = [10, 20, 30, 40, 50]

print(mean(numbers))
print(median(numbers))


# ==================================================
#              END OF STATISTICS LIBRARY
# ==================================================
