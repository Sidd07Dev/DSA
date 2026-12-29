class MyStack:

    def __init__(self):
        self.items = []
        

    def push(self, x: int) -> None:
        self.items.append(x)
        for _ in  range((len(self.items)-1)):
            self.items.append(self.items.pop(0))
    
        

    def pop(self) -> int:
        x=self.top()
        self.items.pop(0)
        return x    

    def top(self) -> int:
        x=self.items[0] 
        return x 
        

    def empty(self) -> bool:
        if len(self.items) == 0:
          return True
        return False
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna