
import random

#Node class
class node():
    #our constructor 
    def __init__(self, value):
        self.value= value
        self.next = None
        self.prev = None
        self.head = None
        self.tail = None
#to find the length of the linked list
def findLength(doublyNode):
    if doublyNode is not None:
        count = 1
        current = doublyNode
        original = doublyNode
        #we walk down linked list until we reach the end
        while current.next is not None:
                current = current.next
                count +=1
        #we use original variable to walk back the other way to keep counting the list, 
        #without visiting nodes more than once
        current = original
        while current.prev is not None:
                current = current.prev
                count += 1
        return count 
    else:
        count = 0
        return count

def printList(doublyNode):
    if doublyNode is None:
        print("None")
        return
        
    
    current = doublyNode
    while current.prev is not None:
        current = current.prev
        
    #Walk forward and print the visual chain
    print("List Chain: ", end="")
    while current is not None:
        print(current.value, end=" <-> ")
        current = current.next
    print("None") # Marks the end of the list
    print("The Linked List is length: ", findLength(doublyNode), end="")
    print()
    return
        

if __name__ == "__main__":
    #driver code

    #user inputted length/range of the linked list
    userLength = (input("Enter the length of the linked list between 1 and 20: "))
    #checks if length between 1 and 20, if not then it will print invalid input
    if int(userLength) < 1 or int(userLength) > 20:
        print("Invalid input, try again")
    else:
        #assigns random values to linked list nodes for user's selected length
        doublyNode = node(random.randint(1, 20))
        for i in range(int(userLength)-1):
            prevNode = doublyNode
            doublyNode.next = node(random.randint(1, 20))
            doublyNode = doublyNode.next
            doublyNode.prev = prevNode
        printList(doublyNode)


                     