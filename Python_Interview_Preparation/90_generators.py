# Q90. Create a generator that yields the first N natural numbers.

def natural_numbers(count):
    for number in range(1, count + 1):
        yield number


if __name__ == "__main__":
    print(list(natural_numbers(5)))


# Output:
# [1, 2, 3, 4, 5]
