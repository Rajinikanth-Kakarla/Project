# Q19. Check whether a non-negative integer is an Armstrong number.

def is_armstrong(number):
    if number < 0:
        return False

    digits = [int(char) for char in str(number)]
    power = len(digits)
    return sum(digit ** power for digit in digits) == number


if __name__ == "__main__":
    print(is_armstrong(153))


# Output:
# True
