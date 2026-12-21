class MinStack:

    def __init__(self):
        self.stack = []
        self.ministack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
    
        if not self.ministack:
            self.ministack.append(val)
        else:
            curr_min = self.ministack[-1]
            new_min = min(curr_min, val)
            self.ministack.append(new_min)
        

    def pop(self) -> None:
        self.stack.pop()
        self.ministack.pop()
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.ministack[-1]



        
