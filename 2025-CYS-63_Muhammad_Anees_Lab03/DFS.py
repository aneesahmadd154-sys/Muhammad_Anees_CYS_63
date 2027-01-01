

Graph = {
    'A': ['B','C'],
    'B': ['D','E'],
    'C': ['F','G'],
    'D': [],
    'E': [],
    'F': [],
    'G': [],
}


def DFS(start):

    stack = [start]
    while stack:
        node = stack.pop()
        print(node,end=' ')

        stack = stack + Graph[node][::-1]
print("DFS Traversal: ")
DFS('A')

# This is how this code is working using Stack (last in first out)  start with 'A' the loop will run until the stack is empty, First 'A' it is the only element in the stack the pop will remove A, pop alwasys remove the last element in a list when index is not given

# values of A added in stack : B,C
# pop C
# values of C added in stack : F,G
# pop G
# G doesn't have values , so nothing will be added in the stack
# pop F , it doesn't have values either
# pop B, values of B : D,E in the stack
# pop E, doesn't have values , nothing will add in the stack
# pop D, doesn't have values either , stack is empty now
# loop will stop 
