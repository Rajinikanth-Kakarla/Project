# Q10. Find the longest word in a sentence.

def longest_word(sentence):
    words = sentence.split()
    if not words:
        return None
    return max(words, key=len)


if __name__ == "__main__":
    text = "Python is useful for artificial intelligence"
    print(longest_word(text))


# Output:
# intelligence
