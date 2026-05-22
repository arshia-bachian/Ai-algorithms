from collections import deque
def bfs(graph, start, goal):
    visited = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            print("i have visited: ",node)
            neighbours = graph[node]
            if node==goal:
                print("i have reached the goal, this is my traversed path: ",visited)
            for neighbour in neighbours:
                queue.append(neighbour)


graph = {
    'start':['A','B'],
    'A':['start','A','B'],
    'B':['start','D','C'],
    'C':['B'],
    'D':['B','goal'],
    'E':['A'],
    'F':['A'],
    'goal':['D']
}    

bfs(graph,'start','goal')
