# Q37. Remove special characters, keeping letters, digits, and spaces.

def remove_special_characters(text):
    return "".join(char for char in text if char.isalnum() or char.isspace())


if __name__ == "__main__":
    print(remove_special_characters("Hello, Python! 2026@"))


# Output:
# Hello Python 2026
