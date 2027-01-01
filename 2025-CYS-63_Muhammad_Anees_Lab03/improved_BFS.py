
from collections import deque

Graph = {
 'A': ['B', 'C'],
 'B': ['D', 'E'],
 'C': ['F', 'G'],
 'D': [],
 'E': [],
 'F': [],
 'G': []
}


def bfs(Graph, start,goal=None):
    visited = {start}
    queue = deque([start])
    parent = {
        start : None
    }
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        if node == goal:
            break

        for neighbour in Graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                parent[neighbour] = node
                queue.append(neighbour)

    return order,parent

def build_path(parent,goal):
    if goal not in parent:
        return None
    path = []

    while goal is not None:
        path.append(goal)
        goal = parent[goal]

    return path[::-1]

order,parent = bfs(Graph,'A',goal='G')
path = build_path(parent,'F')

print(order)
print(parent)
print(path)




