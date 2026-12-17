# Q8. Print the first n terms of the Fibonacci series.

def fibonacci(count):
    if count < 0:
        raise ValueError("Count must be non-negative.")

    sequence = []
    first, second = 0, 1

    for _ in range(count):
        sequence.append(first)
        first, second = second, first + second

    return sequence


if __name__ == "__main__":
    print(fibonacci(10))


# Output:
# [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
