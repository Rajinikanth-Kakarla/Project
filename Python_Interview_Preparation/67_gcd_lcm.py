# Q67. Calculate the greatest common divisor and least common multiple of two integers.

from math import gcd


def gcd_lcm(first, second):
    greatest_common_divisor = gcd(first, second)
    least_common_multiple = (
        abs(first * second) // greatest_common_divisor
        if greatest_common_divisor else 0
    )
    return greatest_common_divisor, least_common_multiple


if __name__ == "__main__":
    print(gcd_lcm(12, 18))


# Output:
# (6, 36)
