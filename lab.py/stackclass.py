class Stack:
    def __init__(self):
        self.stack = []
    def is_empty(self):
        return len(self.stack) == 0
    def push(self, item):
        self.stack.append(item)
    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return print("Stack is empty.")
    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        return print("Stack is empty.")
    def size(self):
        return len(self.stack)
s = Stack()
print("Stack empty?", s.is_empty())
s.push(10)
print("After push 10, stack:", s.stack)
s.push(20)
print("After push 20, stack:", s.stack)
print("Peek:", s.peek())
print("Pop:", s.pop())
print("After pop, stack:", s.stack)
print("Size:", s.size())
print("Pop:", s.pop())
print("Stack empty?", s.is_empty())
print("Pop from empty stack:", s.pop())