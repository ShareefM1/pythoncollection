#Node class
class node():
    #our constructor 
    def __init__(self, value):
        self.value= value
        self.next = None
#to find the length of the linked list
def findLength(headNode):
    if headNode is not None:
        count = 1
        current = headNode
        # we use count variable while we go through linked list so we can count nodes
        while True:
            #if statement to ensure we don't loop around forever
            if current.next is None:
                break
            current = current.next
            count += 1
          
        return count 
    else:
        count = 0
        return count
#to concatenate two linked lists
def concatenate(h1, h2):
    #does method call to check the length
    if findLength(h1) < findLength(h2):
        #if h1 is shorter, h2 will be joined to the end of it
        current = h1
        while current.next is not None:
            current = current.next
        current.next = h2
        return h1
    else:
        #if not then h1 will be joined to the end of h2
        current = h2
        while current.next is not None:
            current = current.next
        current.next = h1
        return h2
    
def printList(headNode):
    #to print the list
    if headNode is not None:
        current = headNode
        print("The concatenated Linked List is: ", end="")
        #if headnode not None then we will use for loop to print the list
        for i in range(findLength(headNode)):
            print(current.value, end=" ")
            current = current.next
    ##if the head none is none then we print none     
    else:
        print("None")
    print()
    return
        

if __name__ == "__main__":
    #driver code, case 1
    print("-"*55)
    print("Case 1: ")
    h1 = node(3)
    h1.next = node(4)
    current = h1.next
    current.next = node(5)
    h2 = node(1)
    h2.next = node(2)
    printList(concatenate(h1, h2))
    print("-"*55)
    print("Case 2: ")
    #case 2
    h1 = node(4)
    h1.next = node(5)
    h2 = node(1)
    h2.next = node(2)
    current = h2.next
    current.next = node(3)
    printList(concatenate(h1, h2))


