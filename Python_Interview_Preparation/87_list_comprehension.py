# Q87. Create squares of even numbers from 1 to 10 using a list comprehension.

if __name__ == "__main__":
    squares = [number ** 2 for number in range(1, 11) if number % 2 == 0]
    print(squares)


# Output:
# [4, 16, 36, 64, 100]
