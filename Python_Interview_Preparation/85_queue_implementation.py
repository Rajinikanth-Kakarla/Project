# Q85. Implement a FIFO queue using collections.deque.

from collections import deque


class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, value):
        self.items.append(value)

    def dequeue(self):
        if not self.items:
            raise IndexError("dequeue from empty queue")
        return self.items.popleft()


if __name__ == "__main__":
    queue = Queue()
    queue.enqueue(10)
    queue.enqueue(20)
    print("Removed:", queue.dequeue())
    print("Queue:", list(queue.items))


# Output:
# Removed: 10
# Queue: [20]
