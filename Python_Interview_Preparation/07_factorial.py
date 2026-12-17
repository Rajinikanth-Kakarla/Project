# Q7. Find the factorial of a non-negative integer.

def factorial(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative integers.")

    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


if __name__ == "__main__":
    print(factorial(5))


# Output:
# 120
