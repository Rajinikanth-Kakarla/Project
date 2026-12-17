# Q15. Find common elements in two lists (unique results).

def common_elements(first, second):
    return sorted(set(first).intersection(second))


if __name__ == "__main__":
    a = [1, 2, 3, 4]
    b = [3, 4, 5, 6]
    print(common_elements(a, b))


# Output:
# [3, 4]
