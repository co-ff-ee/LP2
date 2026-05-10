
from queue import PriorityQueue

# 1. Define the target configuration we want to achieve
goal = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 0]] # 0 represents the empty space

# 2. Heuristic Function (h): Counts how many tiles are in the wrong position
# A* uses this 'intelligence' to decide which state is most promising
def heuristic(state):
    count = 0
    for i in range(3):
        for j in range(3):
            # We don't count the empty tile (0), only numbered tiles
            if state[i][j] != 0 and state[i][j] != goal[i][j]:
                count += 1
    return count

# 3. Helper to find the (row, col) coordinates of the blank space (0)
def find_zero(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

# 4. Generate all possible moves (Up, Down, Left, Right) from current state
def neighbors(state):
    x, y = find_zero(state)
    moves = [(1, 0), (-1, 0), (0, 1), (0, -1)] # Down, Up, Right, Left
    result = []

    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        # Ensure the move stays within the 3x3 grid boundaries
        if 0 <= nx < 3 and 0 <= ny < 3:
            # Create a deep copy of the current state to modify
            new_state = [row[:] for row in state]
            # Swap the blank space with the adjacent tile (perform the move)
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            result.append(new_state)
    return result

# 5. Core A* Algorithm
def astar(start):
    pq = PriorityQueue()
    # PriorityQueue stores: (priority_f, actual_cost_g, state)
    # f = g + h (Total cost = Moves made + Heuristic estimate)
    initial_f = 0 + heuristic(start)
    pq.put((initial_f, 0, start))
    
    visited = [] # Keep track of states we've already processed

    while not pq.empty():
        # Pop the state with the LOWEST 'f' value (the most promising one)
        f, g, current = pq.get()

        # Check if current state matches the goal
        if current == goal:
            print(f"Goal Reached in {g} steps!")
            for row in current:
                print(row)
            return

        visited.append(current)

        # Explore possible moves from the current position
        for neighbor in neighbors(current):
            if neighbor not in visited:
                # new_g = moves taken so far + 1 for this new move
                new_g = g + 1
                # Calculate new f = g + h
                new_f = new_g + heuristic(neighbor)
                pq.put((new_f, new_g, neighbor))

# 6. Execution
start = [[1, 2, 3],
         [4, 0, 6],
         [7, 5, 8]]

print("Solving 8-Puzzle using A*...")
astar(start)










################################################################


# What is f, g, and h?
# g: The cost to reach the current state (number of moves from start).
# h: The heuristic (estimated distance to goal).We used "Misplaced Tiles.
# "f: The total estimated cost (f = g + h).
# A* always picks the node with the lowest f.

# Why use a Priority Queue?
# Because we don't want to explore in the order we find things (like BFS); 
# we want to explore the best option first based on the f value.
# Is this "Admissible"?Yes. A heuristic is admissible if it never overestimates the cost. 
# "Misplaced tiles" is admissible because every misplaced tile must be moved at least once.