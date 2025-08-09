# Array Math Showcase
# Demonstrates various NumPy array mathematical operations

import numpy as np

# Create sample arrays
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([10, 20, 30, 40])

# Element-wise addition
addition_result = arr1 + arr2
print("Addition:", addition_result)

# Element-wise subtraction
subtraction_result = arr2 - arr1
print("Subtraction:", subtraction_result)

# Element-wise multiplication
multiplication_result = arr1 * arr2
print("Multiplication:", multiplication_result)

# Element-wise division
division_result = arr2 / arr1
print("Division:", division_result)

# Element-wise power
power_result = arr1 ** 2
print("Power (arr1 squared):", power_result)

# Square root
sqrt_result = np.sqrt(arr2)
print("Square Root of arr2:", sqrt_result)

# Trigonometric functions
sin_result = np.sin(arr1)
print("Sine of arr1:", sin_result)

cos_result = np.cos(arr1)
print("Cosine of arr1:", cos_result)

# Exponential and logarithm
exp_result = np.exp(arr1)
print("Exponential of arr1:", exp_result)

log_result = np.log(arr1)
print("Natural log of arr1:", log_result)