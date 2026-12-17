# Q16. Find the most frequent element; ties are resolved by first occurrence.

from collections import Counter

def most_frequent(numbers):
    if not numbers:
        return None

    counts = Counter(numbers)
    highest_count = max(counts.values())

    for value in numbers:
        if counts[value] == highest_count:
            return value


if __name__ == "__main__":
    values = [1, 2, 2, 3, 3, 3, 4]
    print(most_frequent(values))


# Output:
# 3
