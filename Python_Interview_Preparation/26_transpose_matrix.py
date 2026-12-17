# Q26. Transpose a rectangular matrix.
def transpose(matrix):
    if not matrix:
        return []
    if any(len(row) != len(matrix[0]) for row in matrix):
        raise ValueError("Matrix must be rectangular.")
    return [list(column) for column in zip(*matrix)]

if __name__ == "__main__":
    print(transpose([[1, 2, 3], [4, 5, 6]]))

# Output:
# [[1, 4], [2, 5], [3, 6]]
