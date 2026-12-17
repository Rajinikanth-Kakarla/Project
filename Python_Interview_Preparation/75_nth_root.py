# Q75. Find the real nth root of a non-negative number using binary search.

def nth_root(number, n, precision=1e-7):
    if number < 0 or n <= 0:
        raise ValueError("number must be non-negative and n must be positive")
    if number in (0, 1) or n == 1:
        return float(number)

    low, high = 0.0, max(1.0, float(number))
    while high - low > precision:
        middle = (low + high) / 2
        if middle ** n < number:
            low = middle
        else:
            high = middle
    return (low + high) / 2


if __name__ == "__main__":
    print(round(nth_root(27, 3), 5))


# Output:
# 3.0
