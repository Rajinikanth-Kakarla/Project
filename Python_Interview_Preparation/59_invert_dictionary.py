# Q59. Invert a dictionary, grouping keys that share the same value.

def invert_dictionary(data):
    inverted = {}
    for key, value in data.items():
        inverted.setdefault(value, []).append(key)
    return inverted


if __name__ == "__main__":
    print(invert_dictionary({"a": 1, "b": 2, "c": 1}))


# Output:
# {1: ['a', 'c'], 2: ['b']}
