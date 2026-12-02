
class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val):
        self.stack.append(val)

        if not self.minStack or val <= self.minStack[-1]:
            self.minStack.append(val)

    def pop(self):
        if self.stack:
            val = self.stack.pop()

            if val == self.minStack[-1]:
                self.minStack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.minStack[-1]


# # Creating MinStack object
# obj = MinStack()

# obj.push(10)
# obj.push(20)
# obj.push(5)
# obj.push(15)

# print(obj.top())      # 15
# print(obj.getMin())   # 5

# obj.pop()

# print(obj.top())      # 5
# print(obj.getMin())   # 5

# obj.pop()

# print(obj.getMin())   # 10
