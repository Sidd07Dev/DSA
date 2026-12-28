class myStack:
    def __init__(self, n: int) -> None:
        # Define Data Structures
        self.items =[]
        self.n = n
        self.curr = -1

    
    def isEmpty(self) -> bool:
        # Check if stack is empty
        if len(self.items) == 0:
            return True
        return False

    
    def isFull(self) -> bool:
        # Check if stack is full
        if len(self.items) == self.n:
            return True
        return False

    
    def push(self, x: int) -> None:
        # Insert x at the top of the stack
        if len(self.items) == self.n:
            return -1
        self.items.append(x)
        self.curr+=1

    
    def pop(self) -> None:
        # Removes an element from the top of the stack
        if len(self.items) == 0:
          return -1
        self.items.pop()
        self.curr-=1

    
    def peek(self) -> int:
        # Returns the top element of the stack
        if self.curr == -1:
           return -1
        return self.items[self.curr]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna