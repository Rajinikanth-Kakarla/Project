# Q76. Generate the first N rows of Pascal's triangle.

def pascal_triangle(rows):
    triangle = []
    for row_index in range(rows):
        row = [1] * (row_index + 1)
        for column in range(1, row_index):
            row[column] = (
                triangle[row_index - 1][column - 1]
                + triangle[row_index - 1][column]
            )
        triangle.append(row)
    return triangle


if __name__ == "__main__":
    for row in pascal_triangle(5):
        print(row)


# Output:
# [1]
# [1, 1]
# [1, 2, 1]
# [1, 3, 3, 1]
# [1, 4, 6, 4, 1]
