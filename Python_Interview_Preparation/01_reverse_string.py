# Q1. Reverse a string without using slicing.

def reverse_string(text):
    result = ""
    for char in text:
        result = char + result
    return result


if __name__ == "__main__":
    sample = "python"
    print(reverse_string(sample))


# Output:
# nohtyp
