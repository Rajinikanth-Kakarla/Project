# Q77. Sort a list using bubble sort.

def bubble_sort(values):
    result = values[:]
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result


if __name__ == "__main__":
    print(bubble_sort([5, 1, 4, 2, 8]))


# Output:
# [1, 2, 4, 5, 8]
