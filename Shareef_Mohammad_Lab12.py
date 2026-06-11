

def topological_sort(graph):

    visited = set()
    stack = []

    def dfs(course):
        #note that the current course is now considered visited
        visited.add(course)
        
        #visit all prerequisites and co-requisites through recursion
        for neighbor in graph.get(course, []):
            if neighbor not in visited:
                dfs(neighbor)
                
        #all outgoing edges have been visited so push to stack
        stack.append(course)

    #do a dfs for every course in graph
    for course in graph:
        if course not in visited:
            dfs(course)

    #the sorted elements are held reverse order in the stack
    #so reversing is going to be needed
    stack.reverse()
   

    return stack

def main():
    #keys = courses
    #values = list of courses they point to
    cs_course_graph = {
        "MATH 1113": ["MATH 2211", "CSC 2510"],
        "CSC 1301": ["CSC 1302"],
        "MATH 2211": ["MATH 2212", "CSC 2510", "CSC 2720", "CSC 3210"], 
        "CSC 1302": ["CSC 2720", "CSC 3210", "CSC 3320"],
        "CSC 2510": ["CSC 2720"],
        "MATH 2212": ["MATH 2641", "MATH 3020"],
        "CSC 2720": ["CSC 4520", "CSC 3350", "CSC 4330"],
        "CSC 3210": ["CSC 4330", "CSC 4320"],
        "CSC 3320": ["CSC 4320"],
        "MATH 3020": ["CSC 4520"],
        "CSC 3350": ["CSC 4350", "CSC 4351 & 4352"],
        "MATH 2641": [],
        "CSC 4520": [],
        "CSC 4330": [],
        "CSC 4320": [],
        "CSC 4350": [],
        "CSC 4351 & 4352": []
    }

    #get the correct course order 
    valid_order = topological_sort(cs_course_graph)

    #prints output
    print("Valid order for completing the courses based on topological sort:\n")
    for i, course in enumerate(valid_order, start=1):
        print(f"{i}. {course}")
main()
