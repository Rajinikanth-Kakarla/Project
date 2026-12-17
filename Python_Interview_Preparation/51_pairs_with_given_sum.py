# Q51. Find unique pairs whose sum equals the target.

def pairs_with_sum(values, target):
    seen = set()
    pairs = set()

    for value in values:
        complement = target - value
        if complement in seen:
            pairs.add(tuple(sorted((value, complement))))
        seen.add(value)

    return sorted(pairs)


if __name__ == "__main__":
    print(pairs_with_sum([1, 5, 7, -1, 5], 6))


# Output:
# [(-1, 7), (1, 5)]
