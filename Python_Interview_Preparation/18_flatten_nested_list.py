# Q18. Flatten a two-dimensional list by one level.

def flatten(nested):
    result = []
    for row in nested:
        for value in row:
            result.append(value)
    return result


if __name__ == "__main__":
    values = [[1, 2], [3, 4], [5, 6]]
    print(flatten(values))


# Output:
# [1, 2, 3, 4, 5, 6]
