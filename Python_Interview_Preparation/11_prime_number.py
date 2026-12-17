# Q11. Check whether a number is prime.

def is_prime(number):
    if number < 2:
        return False

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True


if __name__ == "__main__":
    print(is_prime(17))


# Output:
# True
