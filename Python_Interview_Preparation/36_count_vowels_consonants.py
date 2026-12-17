# Q36. Count vowels and consonants in a string.

def count_vowels_consonants(text):
    vowels = "aeiou"
    vowel_count = consonant_count = 0

    for char in text.lower():
        if char.isalpha():
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count


if __name__ == "__main__":
    vowels, consonants = count_vowels_consonants("Hello World")
    print("Vowels:", vowels)
    print("Consonants:", consonants)


# Output:
# Vowels: 3
# Consonants: 7
