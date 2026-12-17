# Q24. Find the missing number from 1..n (exactly one is missing).
def find_missing(numbers, n):
    return n * (n + 1) // 2 - sum(numbers)

if __name__ == "__main__":
    print(find_missing([1, 2, 3, 5, 6], 6))

# Output:
# 4
