# Q64. Count how often each value appears in a dictionary.

from collections import Counter


def value_frequency(data):
    return dict(Counter(data.values()))


if __name__ == "__main__":
    data = {"a": "red", "b": "blue", "c": "red", "d": "green", "e": "blue"}
    print(value_frequency(data))


# Output:
# {'red': 2, 'blue': 2, 'green': 1}
