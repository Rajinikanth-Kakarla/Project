# Q65. Find the symmetric difference between two sets.

def symmetric_difference(first, second):
    return first ^ second


if __name__ == "__main__":
    print(sorted(symmetric_difference({1, 2, 3, 4}, {3, 4, 5, 6})))


# Output:
# [1, 2, 5, 6]
