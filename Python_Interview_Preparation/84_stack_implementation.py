# Q84. Implement a stack using a list and demonstrate push, pop, and peek.

class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if not self.items:
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):
        if not self.items:
            raise IndexError("peek from empty stack")
        return self.items[-1]


if __name__ == "__main__":
    stack = Stack()
    stack.push(10)
    stack.push(20)
    print("Top:", stack.peek())
    print("Removed:", stack.pop())
    print("Stack:", stack.items)


# Output:
# Top: 20
# Removed: 20
# Stack: [10]
