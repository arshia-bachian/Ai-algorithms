# PART A: A* Algorithm for Weighted Graph
# This program finds the shortest path from a start node
# to a goal node using the A* search algorithm.
import heapq
# Graph representation (Adjacency list with weights)
graph = {
    'A': [('B',1), ('C',3)],
    'B': [('D',1), ('E',5)],
    'C': [('F',2)],
    'D': [('G',3)],
    'E': [('G',1)],
    'F': [('G',2)],
    'G': []
}

# Heuristic values h(n)
heuristic = {
    'A':6,
    'B':4,
    'C':4,
    'D':2,
    'E':1,
    'F':2,
    'G':0
}
def astar(start, goal):

    # Priority queue (min-heap)
    open_list = []
    heapq.heappush(open_list, (0, start))

    # Cost from start node
    g_cost = {node: float('inf') for node in graph}
    g_cost[start] = 0

    # To reconstruct the path
    parent = {}

    while open_list:

        # Get node with lowest f(n)
        current = heapq.heappop(open_list)[1]

        # If goal is reached
        if current == goal:

            path = []
            while current in parent:
                path.append(current)
                current = parent[current]

            path.append(start)
            path.reverse()

            print("Shortest Path:", " → ".join(path))
            print("Total Cost:", g_cost[goal])
            return

        # Explore neighbors
        for neighbor, cost in graph[current]:

            new_cost = g_cost[current] + cost

            if new_cost < g_cost[neighbor]:

                g_cost[neighbor] = new_cost
                f_cost = new_cost + heuristic[neighbor]

                heapq.heappush(open_list, (f_cost, neighbor))

                parent[neighbor] = current
# Run algorithm
    astar('A','G')