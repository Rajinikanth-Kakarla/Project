# Q73. Convert a non-negative decimal integer to hexadecimal without using hex().

def decimal_to_hexadecimal(number):
    if number < 0:
        raise ValueError("number must be non-negative")
    if number == 0:
        return "0"

    digits = "0123456789ABCDEF"
    hexadecimal = ""
    while number > 0:
        hexadecimal = digits[number % 16] + hexadecimal
        number //= 16
    return hexadecimal


if __name__ == "__main__":
    print(decimal_to_hexadecimal(255))


# Output:
# FF
