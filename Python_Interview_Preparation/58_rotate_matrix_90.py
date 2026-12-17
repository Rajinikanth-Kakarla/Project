# Q58. Rotate a square matrix 90 degrees clockwise.

def rotate_matrix_90(matrix):
    if any(len(row) != len(matrix) for row in matrix):
        raise ValueError("Matrix must be square")
    return [list(row) for row in zip(*matrix[::-1])]


if __name__ == "__main__":
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    for row in rotate_matrix_90(matrix):
        print(row)


# Output:
# [7, 4, 1]
# [8, 5, 2]
# [9, 6, 3]
