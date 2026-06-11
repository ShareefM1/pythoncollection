#Adjacency list representing the graph
adj = [
    [1, 3],
    [2],
    [4],
    [],
    [0, 3],
    [2]
]

def extract_cycle(adj_list, start):



    #function for depth first search
    def dfs(current_node, path):
        #traverse the graph and visit every neighbor of the node
        for neighbor in adj_list[current_node]:
            # if neighbor is starting node then completed cycle
            if neighbor == start:
                return path + [start]
            
            #if it is an unvisited neighbor then continue traversing
            if neighbor not in path:



                result = dfs(neighbor, path + [neighbor])
                #if cycle found then return
                if result:
                    return result
                    
        #if no cycle containing start node was found then it will return an empty list
        return []

    #starts search and calls dfs function
    return dfs(start, [start])
print(extract_cycle(adj, 0)) # Should print [0, 1, 2, 4, 0]
print(extract_cycle(adj, 1)) # Should print [1, 2, 4, 0, 1]
print(extract_cycle(adj, 3)) # Should print []