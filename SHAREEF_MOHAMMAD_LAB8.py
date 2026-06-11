class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

# Construct the parse tree for ((7 + 3) * (5 - 2))
root = Node('*')
root.left = Node('+')
root.right = Node('-')
root.left.left = Node(7)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(2)

def evaluate(node):
    #Evaluate method used to evaluate the expressions in the tree
    
    #Create a list of operators to check if node is operator
    operators = ['+', '-', '*', '/']
    #checks if node is value
    if node.value not in operators:
        return float(node.value)
    #if not then it goes through a series of if statements and recursive calls
    else:
        #checks type of operator, performs recursive call for both branches
        #and performs operation
        if node.value == "+":
            return evaluate(node.left) + evaluate(node.right)
            
        elif node.value == "-":
            return evaluate(node.left) - evaluate(node.right)
        elif node.value == "*":
            return evaluate(node.left) * evaluate(node.right)
        elif node.value == "/":
            return evaluate(node.left) / evaluate(node.right)

        




print(evaluate(root)) # Should print 30.0