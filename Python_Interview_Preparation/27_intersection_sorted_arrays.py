# Q27. Find the unique intersection of two sorted arrays using two pointers.
def intersection_sorted(first, second):
    i = j = 0
    result = []
    while i < len(first) and j < len(second):
        if first[i] == second[j]:
            if not result or result[-1] != first[i]:
                result.append(first[i])
            i += 1
            j += 1
        elif first[i] < second[j]:
            i += 1
        else:
            j += 1
    return result

if __name__ == "__main__":
    print(intersection_sorted([1, 2, 3, 4, 5], [2, 4, 6, 8]))

# Output:
# [2, 4]
