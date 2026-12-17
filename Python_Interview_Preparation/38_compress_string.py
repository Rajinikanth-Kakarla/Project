# Q38. Compress consecutive repeated characters using character counts.

def compress_string(text):
    if not text:
        return ""

    result = []
    count = 1

    for index in range(1, len(text)):
        if text[index] == text[index - 1]:
            count += 1
        else:
            result.append(text[index - 1] + str(count))
            count = 1

    result.append(text[-1] + str(count))
    return "".join(result)


if __name__ == "__main__":
    print(compress_string("aaabbccccd"))


# Output:
# a3b2c4d1
