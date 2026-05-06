import random

# ---------------------------
# CORE GAME FUNCTIONS (API READY)
# ---------------------------

def player_move(board, position, c):
    """Handles player move if the position is valid."""
    if board[position - 1] == " ":
        board[position - 1] = c
        return True
    return False


def computer_move(board, c2):
    """Computer makes a random valid move."""
    available_positions = [i for i, spot in enumerate(board) if spot == " "]
    if available_positions:
        move = random.choice(available_positions)
        board[move] = c2
        return move  # ✅ return move for backend use
    return None


def check_winner(board):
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


def check_draw(board):
    """Checks if the game is a draw."""
    return " " not in board


# ---------------------------
# MAIN FUNCTION FOR FLASK API
# ---------------------------

def get_ai_move(board, ai_symbol):
    """
    Takes current board and returns AI move index (0-8)
    """
    move = computer_move(board, ai_symbol)
    return move


# ---------------------------
# OPTIONAL: CLI GAME (UNCHANGED EXPERIENCE)
# ---------------------------

def print_board(board):
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")


if __name__ == "__main__":
    board = [" " for _ in range(9)]

    print("Welcome to Tic Tac Toe!")
    print_board(board)

    ch = input("Make your choice (X/O): ")
    ch2 = "O" if ch == "X" else "X"

    while True:
        try:
            pos = int(input("Enter your move (1-9): "))
            if pos < 1 or pos > 9:
                print("Invalid input. Choose between 1-9.")
                continue
        except ValueError:
            print("Please enter a number between 1-9.")
            continue

        if not player_move(board, pos, ch):
            print("Position already taken. Try again.")
            continue

        print_board(board)

        if check_winner(board) == ch:
            print("You win!")
            break

        if check_draw(board):
            print("It's a draw!")
            break

        computer_move(board, ch2)
        print("Computer moved:")
        print_board(board)

        if check_winner(board) == ch2:
            print("Computer wins!")
            break

        if check_draw(board):
            print("It's a draw!")
            break