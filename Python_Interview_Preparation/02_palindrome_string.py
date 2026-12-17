# Q2. Check whether a string is a palindrome.

def is_palindrome(text):
    return text == text[::-1]


if __name__ == "__main__":
    sample = "madam"
    print(is_palindrome(sample))


# Output:
# True
