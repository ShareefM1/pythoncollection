#make class for tree
class Tree:

    def __init__(self, value = 0, left = None, right = None):
        self.value = value
        self.left = left
        self.right = right


#function that lab slides asked for
def is_valid_AVL_tree(root):
    #inner function checks if tree valid
    def check_avl(node, min_val, max_val):
        #check if tree empty
        if not node:
            return True, 0
        


#check node value, see if it's between "min_val" and "max_val"
        if not (min_val < node.value < max_val):
            return False, 0
        
    #current node value now new maximum boundary
        left_is_avl, left_height = check_avl(node.left, min_val, node.value)
        
        #current node value now new minimum boundary
        right_is_avl, right_height = check_avl(node.right, node.value, max_val)

        
        
        
        #check if either subtree is invalid
        if not left_is_avl or not right_is_avl:
            return False, 0

        #check difference between heights is no more than 1
        if abs(left_height - right_height) > 1:
            return False, 0

        #return True if passed each check and the current height of this node
        return True, 1 + max(left_height, right_height)


    #check root, use infinity for the bounds
    is_avl, treeHeight = check_avl(root, float('-inf'), float('inf'))



    return is_avl





#driver code
def main():
    #case 1 from lab slides



    root1 =Tree(3)
    root1.left =Tree(1)
    root1.right =Tree(5)
    root1.right.left =Tree(4)
    root1.right.right =Tree(8)
    
    print("Case 1 (Valid AVL Tree):", is_valid_AVL_tree(root1)) 


    #case 2 from the lab slides
    root2 =Tree(3)
    root2.left =Tree(1)

    root2.right =Tree(5)
    root2.right.left =Tree(4)
    root2.right.right =Tree(2) 
    print("Case 2 (Balanced, but not BST):", is_valid_AVL_tree(root2)) 

#case 3 from the lab slides
    root3 = Tree(3)

    root3.left = Tree(1)
    root3.right = Tree(5)
    root3.right.left = Tree(4)
    root3.right.right = Tree(8)
    root3.right.right.right = Tree(9)
    
    
    print("Case 3 (BST, but not balanced):", is_valid_AVL_tree(root3)) 
main()