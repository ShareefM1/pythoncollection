import heapq
import math

#couldn't name the class "75thPercentileMonitor" because terminal would display "SyntaxError: invalid decimal literal", 
#so I renamed it since class names can't start with a number
class PercentileMonitor75th:
    def __init__(self):
        #the max-heap for the lower 75% of data

        self.max_heap = []
        #the min-heap for the upper 25% of data
        self.min_heap = []
        self.total_elements = 0

    def add(self, num):
        self.total_elements += 1
        

        #if/else to determine which heap to add it to
        if not self.max_heap or num <= -self.max_heap[0]:
            heapq.heappush(self.max_heap, -num)
        else:

            heapq.heappush(self.min_heap, num)
            
        
        #then rebalance the heaps
        #max_heap must be exactly 75% of total elements
        target_max_heap_size = math.ceil(0.75 * self.total_elements)
        #If too many elements move largest to min_heap
        if len(self.max_heap) > target_max_heap_size:
            val = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, val)
        #if the opposite occurs and max_heap has too few elements, move smallest from min heap to max heap
        elif len(self.max_heap) < target_max_heap_size:
            val = heapq.heappop(self.min_heap)

            heapq.heappush(self.max_heap, -val)

    def get_75th(self):
        if not self.max_heap:
            return None
        #put 75th percentile at the root of the maxheap
        return -self.max_heap[0]




#driver code 


monitor1 = PercentileMonitor75th()
data1 =   [7, 12, 15, 18, 23, 27, 31, 34, 39, 42, 46, 51, 55, 61, 66, 70, 74, 82, 89, 95]
for num in data1:
    monitor1.add(num)

print(f"Case 1 Expected: 66, Got: {monitor1.get_75th()}")

monitor2 = PercentileMonitor75th()
data2 = [7, 12, 15, 18, 23, 27, 31, 34, 39, 42, 46, 51, 55, 61, 66, 70, 74, 82, 89, 95, 100]
for num in data2:
    monitor2.add(num)
print(f"Case 2 Expected: 70, Got: {monitor2.get_75th()}")