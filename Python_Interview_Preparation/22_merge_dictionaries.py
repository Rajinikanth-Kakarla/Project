# Q22. Merge two dictionaries (the second dictionary overrides duplicate keys).
def merge_dictionaries(first, second):
    return {**first, **second}

if __name__ == "__main__":
    a = {"name": "John", "age": 22}
    b = {"city": "Hyderabad", "course": "AI"}
    print(merge_dictionaries(a, b))

# Output:
# {'name': 'John', 'age': 22, 'city': 'Hyderabad', 'course': 'AI'}
