# Q83. Find the first index of a target using linear search.

def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


if __name__ == "__main__":
    print(linear_search([10, 20, 30, 40], 30))


# Output:
# 2
