# Q46. Find the Kth largest distinct element in a list.

def kth_largest(values, k):
    unique_values = sorted(set(values), reverse=True)
    if k < 1 or k > len(unique_values):
        raise ValueError("k is outside the available distinct elements")
    return unique_values[k - 1]


if __name__ == "__main__":
    print(kth_largest([3, 2, 1, 5, 6, 4, 5], 2))


# Output:
# 5
