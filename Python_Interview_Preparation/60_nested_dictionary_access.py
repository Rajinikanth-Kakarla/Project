# Q60. Safely retrieve a nested dictionary value using a list of keys.

def get_nested_value(data, keys, default=None):
    current = data
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return default
        current = current[key]
    return current


if __name__ == "__main__":
    employee = {"department": {"team": {"lead": "Anita"}}}
    print(get_nested_value(employee, ["department", "team", "lead"]))
    print(get_nested_value(employee, ["department", "manager"], "Not found"))


# Output:
# Anita
# Not found
