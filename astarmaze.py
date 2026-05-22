# PART B: A* Algorithm for Maze Path Finding
# This program finds the shortest path in a grid maze
# using the A* algorithm and Manhattan Distance heuristic.
import heapq

# Maze representation
maze = [
    ['S',0,0,0],
    [1,1,0,1],
    [0,0,0,0],
    [0,1,1,'G']
]

rows = len(maze)
cols = len(maze[0])

start = (0,0)
goal = (3,3)

# Manhattan Distance heuristic
def heuristic(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar():

    open_list = []
    heapq.heappush(open_list,(0,start))

    g_cost = {start:0}

    parent = {}

    visited = set()

    while open_list:

        current = heapq.heappop(open_list)[1]

        if current == goal:

            path = []
            while current in parent:
                path.append(current)
                current = parent[current]

            path.append(start)
            path.reverse()

            print("Path:")
            for p in path:
                print(p,end=" → ")

            return

        visited.add(current)

        x,y = current

        # Possible moves
        moves = [(1,0),(-1,0),(0,1),(0,-1)]

        for dx,dy in moves:

            nx = x + dx
            ny = y + dy

            neighbor = (nx,ny)

            if 0 <= nx < rows and 0 <= ny < cols:

                if maze[nx][ny] != 1 and neighbor not in visited:

                    new_cost = g_cost[current] + 1

                    if neighbor not in g_cost or new_cost < g_cost[neighbor]:

                        g_cost[neighbor] = new_cost

                        f_cost = new_cost + heuristic(neighbor,goal)

                        heapq.heappush(open_list,(f_cost,neighbor))

                        parent[neighbor] = current


astar()