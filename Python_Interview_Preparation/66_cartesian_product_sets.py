# Q66. Find the Cartesian product of two sets.

def cartesian_product(first, second):
    return sorted((a, b) for a in first for b in second)


if __name__ == "__main__":
    print(cartesian_product({1, 2}, {"a", "b"}))


# Output:
# [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]
