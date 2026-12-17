# Q25. Find the longest word in a sentence.
def longest_word(sentence):
    words = sentence.split()
    return max(words, key=len) if words else None

if __name__ == "__main__":
    print(longest_word("Artificial intelligence is interesting"))

# Output:
# intelligence
