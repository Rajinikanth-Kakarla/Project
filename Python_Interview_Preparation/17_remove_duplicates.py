# Q17. Remove duplicates from a list while preserving order (without set()).

def remove_duplicates(numbers):
    result = []
    for value in numbers:
        if value not in result:
            result.append(value)
    return result


if __name__ == "__main__":
    values = [1, 2, 2, 3, 4, 4, 5]
    print(remove_duplicates(values))


# Output:
# [1, 2, 3, 4, 5]
