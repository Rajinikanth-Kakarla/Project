# Q29. Create a NumPy array and calculate basic statistics.
# Requirement: pip install numpy
import numpy as np

if __name__ == "__main__":
    values = np.array([10, 20, 30, 40])
    print(values)
    print(values.mean())
    print(values.max())
    print(values.min())

# Output:
# [10 20 30 40]
# 25.0
# 40
# 10
