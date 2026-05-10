# 1. N-Queens: Backtracking (The "Check" Method)
# This version uses your logic. It manually "scans" the board to check for safety.

# Simple N-Queens using Backtracking
N = 4
board = [[0, 0, 0, 0],
         [0, 0, 0, 0],
         [0, 0, 0, 0],
         [0, 0, 0, 0]]

def is_safe(row, col):
    # 1. Check this row on the left side
    for j in range(col):
        if board[row][j] == 1:
            return False

    # 2. Check upper diagonal on the left side
    i = row
    j = col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i = i - 1
        j = j - 1

    # 3. Check lower diagonal on the left side
    i = row
    j = col
    while i < N and j >= 0:
        if board[i][j] == 1:
            return False
        i = i + 1
        j = j + 1 # Error fix: should be j - 1 for left side check

    return True

# Corrected lower diagonal check for simple version:
def is_safe_simple(row, col):
    # Check row on left
    for j in range(col):
        if board[row][j] == 1: return False
    
    # Check upper diagonal on left
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1: return False
        i -= 1
        j -= 1
        
    # Check lower diagonal on left
    i, j = row, col
    while i < N and j >= 0:
        if board[i][j] == 1: return False
        i += 1
        j -= 1
    return True

def solve(col):
    # If all queens are placed
    if col >= N:
        return True

    # Try placing queen in each row of this column
    for i in range(N):
        if is_safe_simple(i, col):
            board[i][col] = 1 # Place queen

            # Move to next column
            if solve(col + 1) == True:
                return True

            # If not working, remove queen (Backtrack)
            board[i][col] = 0
            
    return False

# Execution
if solve(0) == True:
    print("using backtracking")
    for row in board:
        print(row)
else:
    print("No solution")





"""" THEORY: N-QUEENS PROBLEM

1. GOAL:
   Place N queens on an N x N board so no two queens attack each other.
   They cannot be in the same row, same column, or same diagonal.

2. LOGIC:
   - We place queens column by column (starting from 0).
   - For each column, we try placing a queen in every row (0 to N-1).
   - Before placing, we check if it is 'Safe' from queens on the left.

3. BACKTRACKING:
   - If we reach a column where no row is safe, we go back to the 
     previous column and move that queen to the next possible row.

4. VIVA QUESTIONS:
   - Q: Why check only the left side?
   - A: Because we are placing queens from left to right. There are 
        no queens on the right side yet.
   - Q: What is the time complexity?
   - A: Exponential, O(N!).
"""