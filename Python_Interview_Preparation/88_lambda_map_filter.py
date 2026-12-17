# Q88. Use lambda, map, and filter to double even numbers.

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6]
    even_numbers = filter(lambda number: number % 2 == 0, numbers)
    doubled = list(map(lambda number: number * 2, even_numbers))
    print(doubled)


# Output:
# [4, 8, 12]
