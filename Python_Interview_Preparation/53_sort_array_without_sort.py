# Q53. Sort a list without using sort() or sorted().

def sort_array(values):
    result = values[:]

    for index in range(len(result)):
        minimum_index = index
        for current in range(index + 1, len(result)):
            if result[current] < result[minimum_index]:
                minimum_index = current
        result[index], result[minimum_index] = result[minimum_index], result[index]

    return result


if __name__ == "__main__":
    print(sort_array([64, 25, 12, 22, 11]))


# Output:
# [11, 12, 22, 25, 64]
