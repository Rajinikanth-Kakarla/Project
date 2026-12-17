# Q4. Find duplicate elements in a list.

def find_duplicates(values):
    seen = set()
    duplicates = set()

    for value in values:
        if value in seen:
            duplicates.add(value)
        else:
            seen.add(value)

    return sorted(duplicates)


if __name__ == "__main__":
    data = [1, 2, 3, 2, 4, 5, 1]
    print(find_duplicates(data))


# Output:
# [1, 2]
