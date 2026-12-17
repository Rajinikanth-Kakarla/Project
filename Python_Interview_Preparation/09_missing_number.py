# Q9. Find the missing number from the range 1..n (exactly one is missing).

def find_missing_number(numbers, n):
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(numbers)


if __name__ == "__main__":
    values = [1, 2, 4, 5]
    print(find_missing_number(values, 5))


# Output:
# 3
