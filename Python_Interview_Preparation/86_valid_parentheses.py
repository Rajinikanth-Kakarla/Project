# Q86. Check whether brackets in a string are balanced.

def has_valid_parentheses(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


if __name__ == "__main__":
    print(has_valid_parentheses("{[()]}"))
    print(has_valid_parentheses("{[(])}"))


# Output:
# True
# False
