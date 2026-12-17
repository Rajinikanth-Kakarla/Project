# Q72. Convert a binary string to decimal without using int(value, 2).

def binary_to_decimal(binary):
    if not binary or any(bit not in "01" for bit in binary):
        raise ValueError("Input must be a non-empty binary string")

    decimal = 0
    for bit in binary:
        decimal = decimal * 2 + int(bit)
    return decimal


if __name__ == "__main__":
    print(binary_to_decimal("1101"))


# Output:
# 13
