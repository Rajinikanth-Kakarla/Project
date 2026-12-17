# Q43. Check whether two strings are isomorphic.

def are_isomorphic(first, second):
    if len(first) != len(second):
        return False

    forward = {}
    reverse = {}
    for char_a, char_b in zip(first, second):
        if char_a in forward and forward[char_a] != char_b:
            return False
        if char_b in reverse and reverse[char_b] != char_a:
            return False
        forward[char_a] = char_b
        reverse[char_b] = char_a

    return True


if __name__ == "__main__":
    print(are_isomorphic("egg", "add"))


# Output:
# True
