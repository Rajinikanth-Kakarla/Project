# Q6. Check whether two strings are anagrams (ignoring spaces and case).

def are_anagrams(first, second):
    normalize = lambda value: sorted(
        char.lower() for char in value if not char.isspace()
    )
    return normalize(first) == normalize(second)


if __name__ == "__main__":
    print(are_anagrams("listen", "silent"))


# Output:
# True
