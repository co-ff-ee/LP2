from itertools import permutations

# Graph representing distances between cities
graph = {
    'A': {'B': 10, 'C': 15, 'D': 20},
    'B': {'A': 10, 'C': 35, 'D': 25},
    'C': {'A': 15, 'B': 35, 'D': 30},
    'D': {'A': 20, 'B': 25, 'C': 30}
}

cities = list(graph.keys())
min_path = float('inf')
best_route = None

# Generate all possible permutations (Brute Force Search)
for path in permutations(cities):
    current_cost = 0
    # Calculate cost of the path (e.g., A -> B -> C -> D)
    for i in range(len(path)-1):
        current_cost += graph[path[i]][path[i+1]]

    # Add cost to return to the starting city (D -> A)
    current_cost += graph[path[-1]][path[0]]

    if current_cost < min_path:
        min_path = current_cost
        best_route = path

print("Minimum Cost:", min_path)
print("Best Route:", best_route)
















# THEORY: A* AND TSP

# 1. A* FOR MAZE PATHFINDING:
#    - It combines the benefits of Dijkstra (path cost) and Greedy Search (heuristic).
#    - f(n) = g(n) + h(n)
#    - g(n): Actual distance from start to current node.
#    - h(n): Estimated distance from current to goal (Manhattan Distance).

# 2. TRAVELLING SALESMAN PROBLEM (TSP):
#    - Definition: Finding the shortest possible route that visits every city 
#      exactly once and returns to the starting city.
#    - Nature: It is an NP-Hard problem.
#    - Approaches: Brute force (used here), Dynamic Programming, or Heuristic 
#      approaches (Genetic Algorithms).

# 3. VIVA QUESTIONS:
#    - Q: Why use Manhattan distance in Maze?
#    - A: Because in a grid, we usually move only Up, Down, Left, or Right.
#    - Q: What makes A* 'optimal'?
#    - A: If the heuristic h(n) never overestimates the actual cost (it is admissible).
