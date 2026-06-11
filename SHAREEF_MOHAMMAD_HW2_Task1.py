import heapq

def get_all_pairs_shortest_path(graph):


    #determine node count to size matrix
    num_nodes = len(graph)
    
    #make a matrix with infinity for all distances

    
    matrix = [[float('inf')] * num_nodes for _ in range(num_nodes)]
    


    #use dijkstra's algorithm on each node
    for start_node in range(num_nodes):


        start_str = str(start_node)
        
        #and then priority queue is going to store
        #tuples of (current_distance, current_node)
        pq = [(0, start_str)]
        matrix[start_node][start_node] = 0
        
        while pq:
            current_dist, current_node = heapq.heappop(pq)
            u_idx = int(current_node)
            
            #to help speed it up, if a longer path than already stored is found then just skip it
            if current_dist > matrix[start_node][u_idx]:
                continue
                
            #check neighbors of current node
            for neighbor, weight in graph.get(current_node, []):
                v_idx = int(neighbor)


                distance = current_dist + weight
                
                #if shorter path to neighbor found then update it and push to heap
                if distance < matrix[start_node][v_idx]:
                    matrix[start_node][v_idx] = distance


                    heapq.heappush(pq, (distance, neighbor))
                    
    return matrix





#driver code


weightedGraph = {
    '0': [('1', 2), ('2', 8), ('3', 3)],
    '1': [('0', 2), ('5', 7)],
    '2': [('0', 8), ('3', 4), ('4', 2)],
    '3': [('0', 3), ('2', 4), ('4', 1)],
    '4': [('2', 2), ('3', 1), ('5', 12)],
    '5': [('4', 12), ('1', 7)]
}



shortest_paths = get_all_pairs_shortest_path(weightedGraph)
for row in shortest_paths:
    print(row)