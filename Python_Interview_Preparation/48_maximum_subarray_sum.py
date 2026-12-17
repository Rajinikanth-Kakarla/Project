# Q48. Find the maximum contiguous subarray sum using Kadane's algorithm.

def maximum_subarray_sum(values):
    if not values:
        raise ValueError("values must not be empty")

    current_sum = best_sum = values[0]
    for value in values[1:]:
        current_sum = max(value, current_sum + value)
        best_sum = max(best_sum, current_sum)

    return best_sum


if __name__ == "__main__":
    print(maximum_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))


# Output:
# 6
