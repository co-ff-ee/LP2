# N-Queens using Branch and Bound (Simple Version)
N = 4

# The board
board = [[0,0,0,0],
         [0,0,0,0],
         [0,0,0,0],
         [0,0,0,0]]

# Help arrays to "Remember" blocked paths
# These act as the "Bounds"
rows = [False] * N
diag1 = [False] * (2 * N) # For row + col
diag2 = [False] * (2 * N) # For row - col

def solve_bnb(col):
    # Base Case: All columns filled
    if col >= N:
        return True

    for i in range(N):
        # Check if the row or diagonals are already blocked
        # (i - col + N) ensures the index is never negative
        if rows[i] == False and diag1[i + col] == False and diag2[i - col + N] == False:
            
            # 1. Place Queen and "Bind" (Block) the paths
            board[i][col] = 1
            rows[i] = True
            diag1[i + col] = True
            diag2[i - col + N] = True

            # 2. Go to next column
            if solve_bnb(col + 1) == True:
                return True

            # 3. Backtrack: Remove Queen and "Unbind" (Unblock)
            board[i][col] = 0
            rows[i] = False
            diag1[i + col] = False
            diag2[i - col + N] = False

    return False

# Run
if solve_bnb(0) == True:
    for r in board:
        print(r)
else:
    print("No solution")








""" THEORY: BRANCH AND BOUND (N-QUEENS)

1. WHAT IS IT?
   Branch and Bound is an optimization of Backtracking. It uses 
   extra memory (lists) to avoid checking invalid paths.

2. THE "BOUNDS":
   - Instead of scanning the board with a loop, we use 3 lists:
     a) Rows list
     b) Diagonal 1 list (row + col)
     c) Diagonal 2 list (row - col)
   - If a list value is True, that 'branch' is already blocked.

3. WHY IS IT BETTER?
   - In Backtracking, checking 'is_safe' takes O(N) time because of loops.
   - In Branch and Bound, checking safety takes O(1) time because we 
     just check if a list index is True or False.

4. VIVA TIP:
   - Examiner: "What is the index for the second diagonal?"
   - Answer: "We use (row - col + N) to make sure the index is always 
     a positive number for our list."
"""