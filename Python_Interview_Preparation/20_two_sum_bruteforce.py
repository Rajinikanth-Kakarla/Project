# Q20. Find all index pairs whose values add up to the target (brute force).
def two_sum_pairs(numbers, target):
    pairs = []
    for left in range(len(numbers)):
        for right in range(left + 1, len(numbers)):
            if numbers[left] + numbers[right] == target:
                pairs.append((left, right))
    return pairs

if __name__ == "__main__":
    print(two_sum_pairs([2, 7, 11, 15, 3, 6], 9))

# Output:
# [(0, 1), (4, 5)]
