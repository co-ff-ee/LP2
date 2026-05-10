import math

# Initialize the board as a list of 9 empty spaces
board = [" " for x in range(9)]

# Function to display the board in a 3x3 format
def print_board():
    for i in range(0, 9, 3):
        print(board[i:i+3])

# Check if a specific player (p) has won the game
def check_winner(p):
    # All 8 possible winning combinations (rows, cols, diagonals)
    wins = [(0,1,2),(3,4,5),(6,7,8), (0,3,6),(1,4,7),(2,5,8), (0,4,8),(2,4,6)]
    for w in wins:
        if board[w[0]] == board[w[1]] == board[w[2]] == p:
            return True
    return False

# Check if the board is full (no spaces left)
def is_draw():
    return " " not in board

# The Minimax Algorithm: Simulates all moves to find the best outcome
def minimax(is_maximizing):
    # BASE CASES: Return scores if the simulated game ends
    if check_winner("X"): return 1   # AI Wins
    if check_winner("O"): return -1  # Human Wins
    if is_draw(): return 0           # Draw

    if is_maximizing:
        # AI's turn: Try to get the highest score possible
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"          # Make move
                score = minimax(False)  # Recurse for human's turn
                board[i] = " "          # Backtrack (Undo move)
                best_score = max(score, best_score)
        return best_score
    else:
        # Human's turn: AI assumes human will try to get the lowest score (-1)
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"          # Make move
                score = minimax(True)   # Recurse for AI's turn
                board[i] = " "          # Backtrack (Undo move)
                best_score = min(score, best_score)
        return best_score

# Function for AI to select the best index (0-8)
def best_move():
    move = -1
    best_score = -math.inf
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move

# --- MAIN GAME LOOP ---
print("Tic-Tac-Toe: You are 'O', AI is 'X'")
while True:
    # 1. AI Move Logic
    print("\nAI is thinking...")
    board[best_move()] = "X"
    print_board()
    if check_winner("X"):
        print("AI Wins!")
        break
    if is_draw():
        print("It's a Draw!")
        break

    # 2. Human Move Logic
    pos = int(input("Enter position (0-8): "))
    if 0 <= pos <= 8 and board[pos] == " ":
        board[pos] = "O"
    else:
        print("Invalid move! Try again.")
        continue
    
    if check_winner("O"):
        print_board()
        print("You Win!")
        break


#2,6,8 AI wins
# 4,2,3,7, draw













# THEORY: TIC-TAC-TOE USING MINIMAX ALGORITHM

# 1. DEFINITION:
#    Tic-Tac-Toe is a "Zero-Sum Game," meaning one player's gain is 
#    exactly the other player's loss. We use the Minimax algorithm, 
#    which is a type of adversarial search.

# 2. CORE ALGORITHM - MINIMAX:
#    - Maximizer (AI): Tries to get the highest possible score (+1).
#    - Minimizer (Human): Tries to get the lowest possible score (-1).
#    - The algorithm builds a 'Game Tree' of all possible moves until 
#      it reaches a terminal state (Win, Loss, or Draw).

# 3. KEY CONCEPTS:
#    - Recursion: The function calls itself to simulate future turns.
#    - Backtracking: After simulating a move, the AI 'undoes' the move 
#      (board[i] = " ") to try a different branch.
#    - Optimal Play: Minimax assumes the human player will also play 
#      perfectly.

# 4. COMPLEXITY:
#    - Time Complexity: O(b^d) where b is the branching factor (available 
#      moves) and d is the depth (9 for Tic-Tac-Toe).
#    - Space Complexity: O(d) for the recursion stack.

# 5. VIVA QUESTIONS:
#    - Q: Can you beat this AI?
#    - A: No, a correctly implemented Minimax AI for Tic-Tac-Toe will 
#         always either win or result in a draw.
#    - Q: How can we make Minimax faster for bigger games like Chess?
#    - A: By using "Alpha-Beta Pruning" to cut off branches that don't 
#         need to be searched.
