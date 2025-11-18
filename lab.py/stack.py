# stack = []

# def is_empty():
#     return len(stack) == 0

# def push(item):
#     stack.append(item)

# def pop():
#     if not is_empty():
#         return stack.pop()
#     return print("Stack is empty.")

# def peek():
#     if not is_empty():
#         return stack[-1]
#     return print("Stack is empty.")

# def size():
#     return len(stack)

   
# print("Stack empty?", is_empty())  
# push(10)
# push(20)
# push(30)
# print("New Stack after push:", stack) 
# print("Size:", size()) 
# print("Peek:", peek())               
# print("Pop:", pop())                                   
# print("New Stack after pop:", stack)    
# print("Peek:", peek()) 
# print("Size:", size())                
# print("Stack empty?", is_empty())  


# def is_empty(stack):
#     stack3 = [1, 2, 3]
#     return len(stack3) == 0

# stack1 = []
# stack2 = [1, 2, 3]
# print("Is stack1 empty?", is_empty(stack1))  
# print("Is stack2 empty?", is_empty(stack2))  
# print("Is stack3 empty?", is_empty([]))

class Stack:
    def __init__(self):
        self.stack = [1,2,3,4]

    def is_empty(self):
        return len(self.stack) == 0

my_stack = Stack()
print(my_stack.is_empty())