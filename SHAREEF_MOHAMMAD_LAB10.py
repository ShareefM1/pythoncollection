import heapq
class PriorityToDoList:
    def __init__(self):
        #Initialize our heap
        self.heap = []



    def add_task(self, task_name, priority_level):
        # Adds task to heap with priority level
        # sorts by first element
        heapq.heappush(self.heap, (priority_level, task_name))
    def get_most_urgent_task(self):
        #Returns task with highest priority
        if not self.heap:
            return "No tasks available."
        return self.heap[0][1]

    def finish_most_urgent_task(self):
        
        if not self.heap:
            return "No tasks to finish."
        #removes and returns smallest which is highest priority
        priority, task_name = heapq.heappop(self.heap)
        return task_name

    def get_next_n_tasks(self, n):
        # Returns n tasks with highest priority
        if not self.heap:
            return []
        # .nsmallest finds lowest priority numbers
        tasks = heapq.nsmallest(n, self.heap)
        return [task[1] for task in tasks]

    def get_last_n_tasks(self, n):
        # Returns n tasks with the lowest priority
        if not self.heap:
            return []
        # .nlargest gets highest priority nums
        tasks = heapq.nlargest(n, self.heap)
        return [task[1] for task in tasks]

    def change_priority(self, task_name, new_priority):
        #reheapify to keep heap intact
        for i in range(len(self.heap)):
            if self.heap[i][1] == task_name:
                self.heap[i] = (new_priority, task_name)
                heapq.heapify(self.heap) 
                break


def main():
    # Driver code 
    todo = PriorityToDoList()

    print("--- Adding Tasks ---")
    todo.add_task("Finish CS Homework", 2)
    todo.add_task("Reply to Emails", 5)
    todo.add_task("Urgent Project Meeting", 1)
    todo.add_task("Read Chapter 4", 3)
    print(f"Most urgent task right now: {todo.get_most_urgent_task()}")
    
    
    print(f"\n--- Finishing Most Urgent Task ---")
    
    
    print(f"Completed: {todo.finish_most_urgent_task()}")
    print(f"New most urgent task: {todo.get_most_urgent_task()}")

    print(f"\n--- Fetching Multiple Tasks ---")
    print(f"Next 2 tasks to do: {todo.get_next_n_tasks(2)}")
    print(f"Last 2 tasks (lowest priority): {todo.get_last_n_tasks(2)}")

    print(f"\n--- Changing Priorities ---")
    print("Changing 'Reply to Emails' to priority 1...")
    todo.change_priority("Reply to Emails", 1)
    print(f"Most urgent task now: {todo.get_most_urgent_task()}")

main()