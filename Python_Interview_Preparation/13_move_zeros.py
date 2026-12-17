# Q13. Move all zeros to the end while preserving the order of non-zero elements.

def move_zeros(numbers):
    non_zeros = [value for value in numbers if value != 0]
    return non_zeros + [0] * (len(numbers) - len(non_zeros))


if __name__ == "__main__":
    values = [0, 1, 0, 3, 12]
    print(move_zeros(values))


# Output:
# [1, 3, 12, 0, 0]
