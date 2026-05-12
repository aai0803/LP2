from collections import deque

def bfs(graph, start):

    visited = set()

    queue = deque([start])

    visited.add(start)

    while queue:

        vertex = queue.popleft()

        print(vertex, end=" ")

        for neighbour in graph[vertex]:

            if neighbour not in visited:

                visited.add(neighbour)

                queue.append(neighbour)

vertices = int(input("Enter number of vertices: "))

edges = int(input("Enter number of edges: "))

graph = {}

for i in range(vertices):

    graph[i] = []

print("Enter edges (u v):")

for i in range(edges):

    u, v = map(int, input().split())

    graph[u].append(v)

    graph[v].append(u)

start = int(input("Enter starting vertex: "))

print("BFS Traversal:")

bfs(graph, start)




#Output
/*Enter number of vertices: 5
Enter number of edges: 5
Enter edges (u v):
0 1
0 2
1 3
1 4
2 4
Enter starting vertex: 0*/