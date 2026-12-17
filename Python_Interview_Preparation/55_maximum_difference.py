# Q55. Find the maximum values[j] - values[i] where j is greater than i.

def maximum_difference(values):
    if len(values) < 2:
        raise ValueError("At least two values are required")

    minimum_so_far = values[0]
    best_difference = values[1] - values[0]

    for value in values[1:]:
        best_difference = max(best_difference, value - minimum_so_far)
        minimum_so_far = min(minimum_so_far, value)

    return best_difference


if __name__ == "__main__":
    print(maximum_difference([2, 3, 10, 6, 4, 8, 1]))


# Output:
# 8
