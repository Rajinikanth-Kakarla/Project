# Q70. Check whether a positive integer is divisible by the sum of its digits.

def is_harshad_number(number):
    if number <= 0:
        return False
    digit_sum = sum(int(digit) for digit in str(number))
    return number % digit_sum == 0


if __name__ == "__main__":
    print(is_harshad_number(18))


# Output:
# True
