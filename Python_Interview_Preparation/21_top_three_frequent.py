# Q21. Find the three most frequent elements.
from collections import Counter

def top_three_frequent(numbers):
    return Counter(numbers).most_common(3)

if __name__ == "__main__":
    print(top_three_frequent([1, 2, 2, 3, 3, 3, 4, 4, 4, 4]))

# Output:
# [(4, 4), (3, 3), (2, 2)]
