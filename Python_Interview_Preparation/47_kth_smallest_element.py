# Q47. Find the Kth smallest distinct element in a list.

def kth_smallest(values, k):
    unique_values = sorted(set(values))
    if k < 1 or k > len(unique_values):
        raise ValueError("k is outside the available distinct elements")
    return unique_values[k - 1]


if __name__ == "__main__":
    print(kth_smallest([7, 10, 4, 3, 20, 15], 3))


# Output:
# 7
