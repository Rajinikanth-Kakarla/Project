# Q54. Rearrange positive and negative numbers alternately, starting positive, preserving relative order.

def alternate_positive_negative(values):
    positives = [value for value in values if value >= 0]
    negatives = [value for value in values if value < 0]
    result = []

    for index in range(max(len(positives), len(negatives))):
        if index < len(positives):
            result.append(positives[index])
        if index < len(negatives):
            result.append(negatives[index])

    return result


if __name__ == "__main__":
    print(alternate_positive_negative([1, 2, -3, -4, 5, -6]))


# Output:
# [1, -3, 2, -4, 5, -6]
