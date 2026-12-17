# Q49. Return the product of all other elements for each array position, without division.

def product_except_self(values):
    result = [1] * len(values)
    prefix = 1

    for index in range(len(values)):
        result[index] = prefix
        prefix *= values[index]

    suffix = 1
    for index in range(len(values) - 1, -1, -1):
        result[index] *= suffix
        suffix *= values[index]

    return result


if __name__ == "__main__":
    print(product_except_self([1, 2, 3, 4]))


# Output:
# [24, 12, 8, 6]
