
from queue import PriorityQueue

# 1. Define the maze: 0 is path, 1 is wall
maze = [
    [0,0,0,0],
    [1,1,0,1],
    [0,0,0,0],
    [0,1,1,0]
]

start = (0,0)
goal = (3,3)

# Manhattan Distance Heuristic (h)
def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar():
    pq = PriorityQueue()
    # Stores (f_score, current_node, path_cost_g)
    # f = g + h
    pq.put((heuristic(start, goal), start, 0))

    visited = {} # Stores node: min_cost_to_reach

    while not pq.empty():
        f, current, g = pq.get()

        if current == goal:
            print(f"Goal Found at {current} with total cost: {g}")
            return

        x, y = current

        # Explore 4 neighbors
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x+dx, y+dy

            if 0 <= nx < 4 and 0 <= ny < 4 and maze[nx][ny] == 0:
                new_g = g + 1
                # If we found a shorter path to this neighbor, explore it
                if (nx, ny) not in visited or new_g < visited[(nx, ny)]:
                    visited[(nx, ny)] = new_g
                    h = heuristic((nx, ny), goal)
                    pq.put((new_g + h, (nx, ny), new_g))

astar()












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
