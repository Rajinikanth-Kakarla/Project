# Q62. Recursively merge two dictionaries; values from the second dictionary take precedence.

def recursive_merge(first, second):
    result = first.copy()
    for key, value in second.items():
        if isinstance(result.get(key), dict) and isinstance(value, dict):
            result[key] = recursive_merge(result[key], value)
        else:
            result[key] = value
    return result


if __name__ == "__main__":
    first = {"user": {"name": "Asha", "age": 25}, "active": True}
    second = {"user": {"age": 26, "city": "Hyderabad"}}
    print(recursive_merge(first, second))


# Output:
# {'user': {'name': 'Asha', 'age': 26, 'city': 'Hyderabad'}, 'active': True}
