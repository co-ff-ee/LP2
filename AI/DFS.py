from collections import defaultdict

graph = defaultdict(list)

def add_edge(u, v):
    graph[u].append(v)
    graph[v].append(u)

def dfs(vertex, visited):
    # 1. Mark the current node as visited immediately
    visited.add(vertex)
    print(vertex, end=" ")

    # 2. Visit all neighbors of the current vertex
    for neighbor in graph[vertex]:
        # 3. If neighbor is NOT visited, go "deeper" immediately
        if neighbor not in visited:
            # 4. RECURSIVE STEP: This acts like a Stack
            # It finishes one entire branch before returning here
            dfs(neighbor, visited)

# Setup data
add_edge(0, 1)
add_edge(0, 2)
add_edge(1, 3)
add_edge(1, 4)

print("\nDFS (Go Deep First):")
# Start DFS with node 0 and an empty visited set
dfs(0, set())
