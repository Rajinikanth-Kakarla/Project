# Q69. Check whether a number equals the sum of the factorials of its digits.

from math import factorial


def is_strong_number(number):
    if number < 0:
        return False
    return sum(factorial(int(digit)) for digit in str(number)) == number


if __name__ == "__main__":
    print(is_strong_number(145))


# Output:
# True
