import random

# Initialize Game
board = [" " for _ in range(9)]  # 3x3 board represented as a list

def print_board():
    """Prints the current state of the board."""
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")

def player_move(position, c):
    """Handles player move if the position is valid."""
    if board[position-1] == " ":
        board[position-1] = c
        return True
    else:
        print("Position already taken. Try again.")
        return False 

def check_winner():
    """Checks if there is a winner."""
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] != " ":
            return board[condition[0]]
    return None

def check_draw():
    """Checks if the game is a draw."""
    return " " not in board

# ---------- Minimax AI ----------
def minimax(is_maximizing, ai_symbol, player_symbol):
    winner = check_winner()
    if winner == ai_symbol:
        return 1
    elif winner == player_symbol:
        return -1
    elif check_draw():
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = ai_symbol
                score = minimax(False, ai_symbol, player_symbol) #after the computer makes a move, it will check if that move leads to a win for the computer or not
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = player_symbol
                score = minimax(True, ai_symbol, player_symbol) #after the player makes a move, the computer will check if that move leads to a win for the player or not 
                board[i] = " "
                best_score = min(score, best_score)
        return best_score 

def computer_move(ai_symbol, player_symbol):
    """Computer uses Minimax to choose the best move."""
    best_score = -float("inf")
    best_move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = ai_symbol #temporarily make the  move and checking if it procced with that move the computer wins or not
            score = minimax(False, ai_symbol, player_symbol)
            board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i
    if best_move is not None:
        board[best_move] = ai_symbol

# ---------- Game Loop ----------
if __name__ == "__main__":
    print("Welcome to Tic Tac Toe!")
    print_board()

    ch = input("Make your choice (X/O): ")
    ch2 = "O" if ch == "X" else "X"

    while True:
        # Player move
        try:
            pos = int(input("Enter your move (1-9): "))
            if pos < 1 or pos > 9:
                print("Invalid input. Choose between 1-9.")
                continue
        except ValueError:
            print("Please enter a number between 1-9.")
            continue

        if not player_move(pos, ch):
            continue

        print_board()

        if check_winner() == ch:
            print("You win!")
            break
        if check_draw():
            print("It's a draw!")
            break

        # Computer move (Minimax AI)
        computer_move(ch2, ch)
        print("Computer moved:")
        print_board()

        if check_winner() == ch2:
            print("Computer wins!")
            break
        if check_draw():
            print("It's a draw!")
            break
