# Q80. Sort a list using merge sort.

def merge_sort(values):
    if len(values) <= 1:
        return values[:]

    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    return merged + left[i:] + right[j:]


if __name__ == "__main__":
    print(merge_sort([38, 27, 43, 3, 9, 82, 10]))


# Output:
# [3, 9, 10, 27, 38, 43, 82]
