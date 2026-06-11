class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

# insert() is provided - no changes needed 
'''the comment above is from the starter code and says the insert
is provided, but it was not, so I implemented it below'''

def insert(root, value):
    #to check for empty tree
    if root is None:
        return Node(value)
    #if inserted value is less than node value then insert on left
    if value < root.value:
        root.left = insert(root.left, value)
    #else insert on right
    else:
        root.right = insert(root.right, value)
    return root

def height(node):
    # TODO: implement
    #the height of an empty tree is -1
    #so check to see if tree is empty
    if node is None:
        return -1 
    #recursive calls to find the height of the left and right subtrees
    leftHeight = height(node.left)
    rightHeight = height(node.right)
    #calculates and returns height of the tree by taking max between left and right heights and adding 1
    return 1+max(leftHeight,rightHeight)

def find_min(node):
    # TODO: implement
    #check for no node existing
    if node is None:
        return None
    #check for no left child remaining, which means we reached the minimum value
    if node.left is None:
        return node.value
    minVal = find_min(node.left)

    return minVal
    

def find_max(node):
    # TODO: implement
    #check for no node existing
    if node is None:
        return None
    #check for no right child remaining, which means we reached the maximum value
    if node.right is None:
        return node.value
    maxVal = find_max(node.right)

    return maxVal

#driver code below
def main():
    #given node values to insert into the tree
    root = Node(10)
    insert(root, 5)
    insert(root, 15)
    insert(root, 2)
    insert(root, 7)
    insert(root, 20)
    #prints height, minimum value, and maximum value before inserting my own value
    print("---------BEFORE inserting my own value---------")
    print("Height of the tree:", height(root))
    print("Minimum value in the tree:", find_min(root))
    print("Maximum value in the tree:", find_max(root))
    print()
    #my own inserted value:
    insert(root, 89)
    #prints height, minimum value, and maximum value after inserting my own value
    print("---------AFTER inserting my own value---------")
    print("Height of the tree:", height(root))
    print("Minimum value in the tree:", find_min(root))
    print("Maximum value in the tree:", find_max(root))
main()