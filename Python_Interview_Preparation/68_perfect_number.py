# Q68. Check whether a positive integer is a perfect number.

def is_perfect_number(number):
    if number < 2:
        return False

    divisor_sum = 1
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            divisor_sum += divisor
            if divisor != number // divisor:
                divisor_sum += number // divisor
    return divisor_sum == number


if __name__ == "__main__":
    print(is_perfect_number(28))


# Output:
# True
