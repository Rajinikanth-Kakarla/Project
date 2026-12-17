# Q3. Find the second-largest distinct number in a list.

def second_largest(numbers):
    unique_numbers = sorted(set(numbers))
    if len(unique_numbers) < 2:
        return None
    return unique_numbers[-2]


if __name__ == "__main__":
    values = [10, 20, 5, 30, 20]
    print(second_largest(values))


# Output:
# 20
