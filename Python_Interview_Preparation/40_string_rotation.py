# Q40. Check whether one string is a rotation of another.

def is_rotation(first, second):
    return len(first) == len(second) and second in (first + first)


if __name__ == "__main__":
    print(is_rotation("abcd", "cdab"))


# Output:
# True
