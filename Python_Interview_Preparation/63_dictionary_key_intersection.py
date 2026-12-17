# Q63. Find common keys between two dictionaries.

def common_dictionary_keys(first, second):
    return sorted(first.keys() & second.keys())


if __name__ == "__main__":
    print(common_dictionary_keys({"a": 1, "b": 2, "c": 3}, {"b": 20, "c": 30, "d": 40}))


# Output:
# ['b', 'c']
