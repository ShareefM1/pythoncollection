class Node:
    def __init__(self, pid, burst_time):
        self.pid = pid 
        self.burst_time = burst_time 
        self.next = None 

class CircularLinkedList:
    def __init__(self):
        self.head = None
        
    def append(self, pid, burst_time):
       
        new_node = Node(pid, burst_time)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            curr = self.head
            while curr.next != self.head:
                curr = curr.next
            curr.next = new_node
            new_node.next = self.head
            
    def remove(self, node_to_remove):
        if self.is_empty():
            return None
            
        #if the list only has one node
        if self.head.next == self.head and self.head == node_to_remove:
            self.head = None
            return None
            
        curr = self.head
        prev = None
        
        #traverse to find the node and its previous node
        while True:
            if curr == node_to_remove:
                break
            prev = curr
            curr = curr.next
            
        #if the node to remove is the head
        if curr == self.head:
            #finds very last node to update its .next 
            last = self.head
            while last.next != self.head:
                last = last.next
            self.head = curr.next
            last.next = self.head
        else:
            #bypass current node
            prev.next = curr.next
            
        return curr.next #return next process in line
        
    def display(self):
       
        if self.is_empty():
            return
        print("Processes in the list:")
        curr = self.head
        while True:
            print(f"Process {curr.pid}: Remaining Burst Time = {curr.burst_time}")
            curr = curr.next
            if curr == self.head:
                break
                
    def is_empty(self):
       
        return self.head is None

def round_robin_scheduler(processes, quantum_time):
   
    scheduler_list = CircularLinkedList()
    
    #appends to the list
    for pid, burst in processes:
        scheduler_list.append(pid, burst)
        
    scheduler_list.display()
    print("\nStarting Round Robin Scheduling:")
    
    current_time = 0
    curr_node = scheduler_list.head
    
    #runs until all processes are completed
    while not scheduler_list.is_empty():
        print(f"Time: {current_time}, Processing PID: {curr_node.pid}")
        
        #if it finishes within time
        if curr_node.burst_time <= quantum_time:
            time_spent = curr_node.burst_time
            current_time += time_spent
            curr_node.burst_time = 0
            print(f"Process {curr_node.pid} completed.")
            curr_node = scheduler_list.remove(curr_node) # Remove and move to next
            
        # else process needs more time
        else:
            current_time += quantum_time
            curr_node.burst_time -= quantum_time
            print(f"Process {curr_node.pid} now has {curr_node.burst_time} units remaining.")
            curr_node = curr_node.next #moves to next
            
    print("All processes completed.")
    #print total time taken
    print(f"Total time taken: {current_time}") 
#driver code
def main():
    #sample input 
    processes = [(1, 10), (2, 5), (3, 8)] 
   
   
   
   
    quantum_time = 4
    
    
    round_robin_scheduler(processes, quantum_time)
main()