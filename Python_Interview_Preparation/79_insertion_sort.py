# Q79. Sort a list using insertion sort.

def insertion_sort(values):
    result = values[:]
    for index in range(1, len(result)):
        current = result[index]
        position = index - 1
        while position >= 0 and result[position] > current:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = current
    return result


if __name__ == "__main__":
    print(insertion_sort([12, 11, 13, 5, 6]))


# Output:
# [5, 6, 11, 12, 13]
