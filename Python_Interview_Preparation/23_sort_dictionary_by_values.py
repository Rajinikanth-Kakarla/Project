# Q23. Sort a dictionary by values in ascending order.
def sort_by_value(data):
    return dict(sorted(data.items(), key=lambda item: item[1]))

if __name__ == "__main__":
    print(sort_by_value({"A": 50, "B": 20, "C": 80}))

# Output:
# {'B': 20, 'A': 50, 'C': 80}
