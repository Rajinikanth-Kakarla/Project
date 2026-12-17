# Q44. Generate all unique permutations of a string.

from itertools import permutations


def string_permutations(text):
    return sorted({"".join(chars) for chars in permutations(text)})


if __name__ == "__main__":
    print(string_permutations("abc"))


# Output:
# ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
