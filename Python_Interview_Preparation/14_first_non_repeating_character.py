# Q14. Find the first non-repeating character in a string.

from collections import Counter

def first_non_repeating(text):
    counts = Counter(text)
    for char in text:
        if counts[char] == 1:
            return char
    return None


if __name__ == "__main__":
    print(first_non_repeating("aabbcde"))


# Output:
# c
