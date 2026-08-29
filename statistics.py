
import numpy as np
import pandas as pd

# Load CSV dataset
df = pd.read_csv("student_data.csv")

print("===== STUDENT DATA =====")
print(df)

# Convert columns to NumPy arrays
math_scores = df["Math"].to_numpy()
science_scores = df["Science"].to_numpy()

# Calculate mean
mean_math = np.mean(math_scores)

# Calculate standard deviation
std_math = np.std(math_scores)

# Calculate correlation between Math and Science
correlation = np.corrcoef(math_scores, science_scores)[0, 1]

print("\n===== STATISTICS =====")
print("Mean of Math:", mean_math)
print("Standard Deviation of Math:", std_math)
print("Math-Science Correlation:", correlation)