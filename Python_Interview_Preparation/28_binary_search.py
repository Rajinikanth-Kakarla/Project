# Q28. Find the index of a target in a sorted list using binary search.
def binary_search(numbers, target):
    left, right = 0, len(numbers) - 1
    while left <= right:
        middle = (left + right) // 2
        if numbers[middle] == target:
            return middle
        if numbers[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1

if __name__ == "__main__":
    print(binary_search([1, 3, 5, 7, 9, 11], 7))

# Output:
# 3
