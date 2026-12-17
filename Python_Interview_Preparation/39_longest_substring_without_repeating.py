# Q39. Find the length of the longest substring without repeating characters.

def longest_unique_substring_length(text):
    last_seen = {}
    left = 0
    longest = 0

    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        longest = max(longest, right - left + 1)

    return longest


if __name__ == "__main__":
    print(longest_unique_substring_length("abcabcbb"))


# Output:
# 3
