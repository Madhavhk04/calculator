class Calculator:
    def __init__(self):
        self.operands=[]
        self.history=[]

    def calculate(self,a, b,op):
        self.operands.append(a)
        self.operands.append(b)
        if op =="+":
            result =a+b
        elif op =="-":
            result =a-b
        elif op=="*":
            result =a*b
        elif op=="/":
            if b==0:
                return "Error: Division by zero"
            result =a/b
        else:
            return "Error: Invalid operation"
        
        self.history.append((a,b,op,result))

        return result
    
    def undo(self):
        if not self.history:
            return "Nothing to undo"
            return
        print("History:",self.history.pop())
    
    def show_history(self):
        print("Calculation History:")
        for step in reversed(self.history):
            print(step)

calc=Calculator()
print(calc.calculate(10, 5, "+"))
print(calc.calculate(10, 0, "/"))
print(calc.calculate(7, 3, "*"))
calc.show_history()
calc.undo()