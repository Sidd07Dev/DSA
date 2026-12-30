class MinStack:

    def __init__(self):
        self.items =[]
        

    def push(self, value: int) -> None:
        push_val = []
        if len(self.items) == 0:
            push_val.append(value)
            push_val.append(value)
            
        else:
            top_val = self.top1()
            min_val = min(value,top_val[-1])
            push_val.append(value)
            push_val.append(min_val)
        
        self.items.append(push_val)

        

    def pop(self) -> None:
        self.items.pop()
        

    def top1(self) -> int:
        return self.items[-1]

    def top(self) -> int:
        top_val = self.items[-1]
        return top_val[0]
        

    def getMin(self) -> int:
        top_val = self.top1()
        return top_val[-1] 
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()