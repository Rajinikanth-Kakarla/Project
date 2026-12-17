# Q92. Overload the + operator to add two 2D points.

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


if __name__ == "__main__":
    print(Point(2, 3) + Point(4, 5))


# Output:
# Point(6, 8)
