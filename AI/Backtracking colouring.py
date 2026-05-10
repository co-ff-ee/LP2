# Problem 10: Graph Coloring using Backtracking (CSP)

graph = {
    0: [1, 2, 3],
    1: [0, 2],
    2: [0, 1, 3],
    3: [0, 2]
}

# The set of available colors
available_colors = ["Red", "Green", "Blue"]

# Dictionary to store node:color mapping
color_map = {}

def is_safe(node, color):
    # Check neighbors to see if they already have this color
    for neighbor in graph[node]:
        if neighbor in color_map and color_map[neighbor] == color:
            return False
    return True

def solve_csp(node_index):
    # BASE CASE: All nodes are colored
    if node_index == len(graph):
        return True

    nodes = list(graph.keys())
    current_node = nodes[node_index]

    # Try assigning each color from the available list
    for color in available_colors:
        if is_safe(current_node, color):
            # Assign color
            color_map[current_node] = color

            # Recursively try to color the rest of the graph
            if solve_csp(node_index + 1):
                return True

            # If it leads to a dead end, BACKTRACK
            del color_map[current_node]

    return False

# Execute
if solve_csp(0):
    print("Graph Coloring Solution (CSP):")
    for node, color in color_map.items():
        print(f"Node {node}: {color}")
else:
    print("No solution exists with these colors.")



















"""THEORY: GRAPH COLORING AS A CONSTRAINT SATISFACTION PROBLEM (CSP)

1. DEFINITION:
   Graph Coloring is a CSP where the goal is to assign colors to vertices 
   of a graph such that no two adjacent vertices (neighbors) share the 
   same color.

2. CSP COMPONENTS:
   - Variables (X): The nodes of the graph.
   - Domains (D): The set of available colors (e.g., Red, Green, Blue).
   - Constraints (C): Neighboring nodes must have different colors.

3. BACKTRACKING TECHNIQUE:
   - The algorithm picks an uncolored node and tries assigning a color 
     from the domain.
   - It checks the 'is_safe' constraint. If valid, it proceeds to the 
     next node.
   - If it reaches a node that cannot be colored legally, it backtracks 
     to the previous node and tries a different color.

4. COMPLEXITY:
   - Time Complexity: O(m^V) where m is number of colors and V is vertices.
   - Space Complexity: O(V) for the recursion stack.

5. VIVA QUESTIONS:
   - Q: What is the 'Chromatic Number'?
   - A: The minimum number of colors needed to color a graph safely.
   - Q: How does Branch & Bound improve this?
   - A: It prunes the search tree by keeping track of the minimum 
        colors used so far to find the most optimal solution."""
