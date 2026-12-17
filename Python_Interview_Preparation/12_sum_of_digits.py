# Q12. Find the sum of the digits of a non-negative integer.

def sum_of_digits(number):
    number = abs(number)
    total = 0

    while number > 0:
        total += number % 10
        number //= 10

    return total


if __name__ == "__main__":
    print(sum_of_digits(12345))


# Output:
# 15
