# Q50. Find elements greater than or equal to every element to their right.

def leader_elements(values):
    leaders = []
    maximum_right = float("-inf")

    for value in reversed(values):
        if value >= maximum_right:
            leaders.append(value)
            maximum_right = value

    return leaders[::-1]


if __name__ == "__main__":
    print(leader_elements([16, 17, 4, 3, 5, 2]))


# Output:
# [17, 5, 2]
