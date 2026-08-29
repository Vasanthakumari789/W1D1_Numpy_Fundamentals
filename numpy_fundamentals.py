
import numpy as np

# 1D Array
array_1d = np.array([10, 20, 30, 40, 50])

# 2D Array
array_2d = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

# 3D Array
array_3d = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print("===== 1D ARRAY =====")
print(array_1d)
print("Shape:", array_1d.shape)

print("\n===== 2D ARRAY =====")
print(array_2d)
print("Shape:", array_2d.shape)

print("\n===== 3D ARRAY =====")
print(array_3d)
print("Shape:", array_3d.shape)
# -----------------------------
# Broadcasting
# -----------------------------
prices = np.array([100, 200, 300])
tax = 0.10

final_prices = prices + (prices * tax)

print("\n===== BROADCASTING =====")
print("Original Prices:", prices)
print("Final Prices:", final_prices)

# -----------------------------
# Vectorised Operations
# -----------------------------
numbers = np.array([1, 2, 3, 4, 5])

print("\n===== VECTORISED OPERATIONS =====")
print("Numbers:", numbers)
print("Square:", numbers ** 2)
print("Double:", numbers * 2)
print("Add 10:", numbers + 10)

# -----------------------------
# Matrix Multiplication
# -----------------------------
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("\n===== MATRIX MULTIPLICATION =====")
print(A @ B)