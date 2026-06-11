#the class that we are using to implement two stacks in a single apython list
class twoStack:
    def __init__(self, n):
        self.n = n
        self.stack = [None]*n
        self.top_left = -1
        self.top_right = n
    
    #to insert the 'item' in left and right stacks
    def push_left(self, item):
        if self.top_left + 1 == self.top_right:
            print("Stack Overflow")
            return
        
        self.top_left += 1
        self.stack[self.top_left] = item
    
    def push_right(self, item):
        if self.top_right - 1 == self.top_left:
            print("Stack Overflow")
            return
        
        self.top_right -= 1
        self.stack[self.top_right] = item
    
#pop methods for both
    def pop_left(self):
        if self.top_left == -1:
            print("Stack Underflow")
            return None
      
        item = self.stack[self.top_left]
        
        self.stack[self.top_left] = None
        self.top_left -= 1
        return item
    def pop_right(self):
        if self.top_right == self.n:
            print("Stack Underflow")
            return None
        item = self.stack[self.top_right]
        self.stack[self.top_right] = None
        self.top_right += 1
        return item
#prints the lengths  
    def len_left(self):
        return self.top_left + 1

    def len_right(self):
        return self.n - self.top_right
#both transfer methods to move elements between stacks
    def transfer_to_left(self, n):
        for i in range(n):
            item = self.pop_right()
            if item is not None:
                self.push_left(item)

    def transfer_to_right(self, n):
        for i in range(n):
            item = self.pop_left()
            if item is not None:
                self.push_right(item)

#included the driver code below to test the twoStack class
userNum = input("Enter the total size of the array: ")
if userNum.isdigit():
    userNum = int(userNum)
    myStack = twoStack(userNum)

    print("\n--- Doing Push ---")
    myStack.push_left(10)
    myStack.push_left(20)
    myStack.push_right(90)
    myStack.push_right(80)
    print(f"Left Length: {myStack.len_left()}")
    print(f"Right Length: {myStack.len_right()}")

    print("\n--- Doing Transfer (Right to Left) ---")
    myStack.transfer_to_left(1)
    print(f"Left Length after the transfer: {myStack.len_left()}")
    print(f"Right Length after transfer: {myStack.len_right()}")

    print("\n--- Doing Pop ---")
    print(f"Popped from Left: {myStack.pop_left()}")
    print(f"Popped from Right: {myStack.pop_right()}")

else:
    print("Invalid input. Please enter an integer.")