from collections import defaultdict

# 1. Initialize an adjacency list to represent the graph
graph = defaultdict(list)

# Function to create an Undirected Graph
def add_edge(u, v):
    graph[u].append(v)
    graph[v].append(u)

def bfs(queue, visited):
    # BASE CASE: If queue is empty, all reachable nodes are visited
    if not queue:
        return

    # 2. Dequeue (remove) the first element from the queue
    vertex = queue.pop(0)
    print(vertex, end=" ")

    # 3. Look at all neighbors of the current vertex
    for neighbor in graph[vertex]:
        # 4. If a neighbor hasn't been visited, mark it and add to queue
        if neighbor not in visited:
            visited.add(neighbor) # Marking here prevents duplicate entries in queue
            queue.append(neighbor)

    # 5. RECURSIVE STEP: Call BFS again with the updated queue
    bfs(queue, visited)

# Setup data
add_edge(0, 1)
add_edge(0, 2)
add_edge(1, 3)
add_edge(1, 4)

print("BFS (Layer-by-Layer):")
# Start BFS with node 0 in the queue and visited set
bfs([0], {0})
