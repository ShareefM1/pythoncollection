

class Node:
    

    def __init__(self, val=None, next=None):
        self.val = val
        self.next = next

def insert_into_circular_list(head, insertVal):
    #Inserts value 
    #    into sorted circular linked list
    new_node = Node(insertVal)
    
    # Handle the empty list scenario
    if head is None:
        new_node.next = new_node
        return new_node # Return reference to the new single node
        
    prev = head
    curr = head.next
    inserted = False
    
    while True:
        # Case 1: Normal placement between two ascending values
        if prev.val <= insertVal <= curr.val:
            inserted = True
            
        
        elif prev.val > curr.val:
            # The value either new max or the new min
            if insertVal >= prev.val or insertVal <= curr.val:
                inserted = True
                
        #if correct spot then insert and break
        if inserted:
            prev.next = new_node
            new_node.next = curr
            return head #return original node
                
                    #then the pointers moveforward
        prev = curr
        curr = curr.next
        
        #if values are identical
        if prev == head:
            break
            
    prev.next = new_node





    new_node.next = curr
    return head # Return the originally given node

def print_circular_list(head):
   
    if not head:
        return "[]"
        
    result = []
    curr = head
    while True:
        result.append(str(curr.val))
        curr = curr.next
        if curr == head:
            break
            
    return "[" + ", ".join(result) + "]"

#driver code below
def main():
    
    
    #sample input
    node3 = Node(3)
    node4 = Node(4)
    node1 = Node(1)
    
    #link them
    node3.next = node4
    node4.next = node1
    node1.next = node3
    
    head = node3 
    insertVal = 2
    
    print(f"Original list starting at head node: {print_circular_list(head)}")
    print(f"Inserting value: {insertVal}")
    
    updated_head = insert_into_circular_list(head, insertVal)
    
   
    print(f"Updated list: {print_circular_list(updated_head)}")
main()