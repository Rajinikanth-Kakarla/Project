# Q82. Find a target index in a sorted list using recursive binary search.

def binary_search_recursive(values, target, left=0, right=None):
    if right is None:
        right = len(values) - 1
    if left > right:
        return -1

    middle = (left + right) // 2
    if values[middle] == target:
        return middle
    if values[middle] > target:
        return binary_search_recursive(values, target, left, middle - 1)
    return binary_search_recursive(values, target, middle + 1, right)


if __name__ == "__main__":
    print(binary_search_recursive([1, 3, 5, 7, 9], 7))


# Output:
# 3
