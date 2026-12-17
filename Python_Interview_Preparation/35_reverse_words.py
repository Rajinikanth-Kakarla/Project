# Q35. Reverse the order of words in a sentence.

def reverse_words(sentence):
    return " ".join(sentence.split()[::-1])


if __name__ == "__main__":
    sentence = "Python is easy to learn"
    print(reverse_words(sentence))


# Output:
# learn to easy is Python
