#Brute Force Approach
def find_unique_brute_force(arr):
    
    for i in range(len(arr)):
        match=0
        count=0
        for j in range(len(arr)):
            count+=1
            if arr[i]==arr[j]:
                match+=1
            if count==(len(arr)):
                if match==1:
                    return arr[i]
                
#ON-ON Approach
def find_unique_ON_ON(arr):
    counter = {}
    for i in range (len(arr)):
        if arr[i] not in counter:
            counter[arr[i]] = 1
        else:
            counter[arr[i]] += 1
    for key in counter:
        if counter[key]==1:
            return key       
        
#ON-O1 Approach
def find_unique_ON_O1(arr):
    uniqueNum = 0
    for i in range(len(arr)):
        uniqueNum ^= arr[i]
    return uniqueNum

#Driver Code
test_cases = [
        [0, 2, -4, 5, 2, 0, -4],       
        [3, 3, 3, 3, 6, 6, 7],          
        [1, 1, 1, 1, 1, 1, 1, 1, 2],    
        [1, 0, 1, 2, 4, 2, 4],          
        [3]                             
    ]
caseCount = 0
for i in test_cases:
    caseCount += 1
    print("Test Case", caseCount, ":", i)
    print('Brute Force:', find_unique_brute_force(i))
    print('ON-ON:', find_unique_ON_ON(i))
    print('ON-O1:', find_unique_ON_O1(i))
    print("-"*50)