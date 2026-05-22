
from queue import LifoQueue
def dfs(graph,start,goal,visited):
    stack = [start]

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.append(node)
            if node == goal:
                printed(visited)
            for neighbours in graph[node]:
                dfs(graph,neighbours,goal,visited)

                