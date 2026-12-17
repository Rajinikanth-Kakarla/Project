# Q97. Reshape and flatten a NumPy array.
# Q97. Requirement: pip install numpy

# Requirement: pip install numpy
import numpy as np


if __name__ == "__main__":
    values = np.arange(1, 7)
    matrix = values.reshape(2, 3)
    print(matrix)
    print(matrix.flatten())


# Output:
# [[1 2 3]
#  [4 5 6]]
# [1 2 3 4 5 6]
