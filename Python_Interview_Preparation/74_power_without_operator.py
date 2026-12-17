# Q74. Calculate an integer power without using ** or pow().

def calculate_power(base, exponent):
    if exponent < 0:
        if base == 0:
            raise ValueError("Zero cannot have a negative exponent")
        return 1 / calculate_power(base, -exponent)

    result = 1
    factor = base
    while exponent > 0:
        if exponent % 2 == 1:
            result *= factor
        factor *= factor
        exponent //= 2
    return result


if __name__ == "__main__":
    print(calculate_power(2, 5))


# Output:
# 32
