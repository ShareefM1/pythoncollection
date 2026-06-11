def find_next_greater(arr):
    # Initialize the result array
    result = [-1] * len(arr)
    # Initialize an empty stack
    stack = []
    #for loop with a nested while loop
    for i in range(len(arr)):
        # Check if the current number is greater than the number associated with the top index
        while stack and arr[i] > arr[stack[-1]]:


            popped_index = stack.pop()
            result[popped_index] = arr[i]
            
        # Push the current index to the stack
        stack.append(i)
        
    return result

# Driver code below
userArray = [2, 1, 4, 3]
print(find_next_greater(userArray))