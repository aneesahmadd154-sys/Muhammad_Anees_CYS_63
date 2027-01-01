Graph = {
 'A': ['B', 'C'],
 'B': ['D', 'E'],
 'C': ['F', 'G'],
 'D': [],
 'E': [],
 'F': [],
 'G': []
}

def BFS(start):
    
    queue = [start]
    while queue:
        node = queue.pop(0)
        print(node,end=' ')

        queue = queue + Graph[node] # this line is doing list concatenation

        # DICTIONARY LOOKUP
        #  Graph[node] , so the node is the key here and this line gives you the values of that key which is in a list , you can get specific values of that key using this Graph[node][0] : it will give you B value in the list of A.
print("BFS Traversal: ")
BFS('A')
 

