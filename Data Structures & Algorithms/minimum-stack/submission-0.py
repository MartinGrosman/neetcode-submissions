class MinStack:
    def __init__(self):
        self.stack = []
        self.MinStack = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if self.MinStack:
            value = min(value, self.MinStack[-1])
            self.MinStack.append(value)
        else:
            self.MinStack.append(value)

    def pop(self) -> None:
        self.stack.pop()
        self.MinStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.MinStack[-1]