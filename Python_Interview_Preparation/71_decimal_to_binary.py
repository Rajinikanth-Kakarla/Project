# Q71. Convert a non-negative decimal integer to binary without using bin().

def decimal_to_binary(number):
    if number < 0:
        raise ValueError("number must be non-negative")
    if number == 0:
        return "0"

    binary = ""
    while number > 0:
        binary = str(number % 2) + binary
        number //= 2
    return binary


if __name__ == "__main__":
    print(decimal_to_binary(13))


# Output:
# 1101
