# Q45. Rotate an array to the right by K positions.

def rotate_array(values, k):
    if not values:
        return []
    k %= len(values)
    return values[-k:] + values[:-k] if k else values[:]


if __name__ == "__main__":
    print(rotate_array([1, 2, 3, 4, 5], 2))


# Output:
# [4, 5, 1, 2, 3]
