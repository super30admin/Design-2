
# Approach:
# I used two stacks to implement the queue.
# New elements go into the first stack, and when the second stack is empty, I move the elements into it.
# This way, the oldest element comes out first, just like a normal queue.

class MyQueue:

    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def push(self, x: int) -> None:
        self.stack1.append(x)

    def pop(self) -> int:
        self.peek()
        return self.stack2.pop()

    def peek(self) -> int:
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())

        return self.stack2[-1]

    def empty(self) -> bool:
        return len(self.stack1) == 0 and len(self.stack2) == 0



# Time Complexity:
# push(): O(1)
# pop(): O(1) amortized
# peek(): O(1) amortized
# empty(): O(1)

# Space Complexity: O(n)