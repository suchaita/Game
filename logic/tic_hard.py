import random

# ---------------------------
# CORE FUNCTIONS (API READY)
# ---------------------------

def check_winner(board):
    win_conditions = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] != " ":
            return board[condition[0]]
    return None


def check_draw(board):
    return " " not in board


# ---------------------------
# MINIMAX (FIXED)
# ---------------------------

def minimax(board, is_maximizing, ai_symbol, player_symbol):
    winner = check_winner(board)

    if winner == ai_symbol:
        return 1
    elif winner == player_symbol:
        return -1
    elif check_draw(board):
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = ai_symbol
                score = minimax(board, False, ai_symbol, player_symbol)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = player_symbol
                score = minimax(board, True, ai_symbol, player_symbol)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score


# ---------------------------
# COMPUTER MOVE (FIXED)
# ---------------------------

def computer_move(board, ai_symbol, player_symbol):
    best_score = -float("inf")
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = ai_symbol
            score = minimax(board, False, ai_symbol, player_symbol)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    if best_move is not None:
        board[best_move] = ai_symbol # needed for cui but for making app we can avoid

    return best_move


# ---------------------------
# MAIN FUNCTION FOR FLASK
# ---------------------------

def get_ai_move(board, ai_symbol):
    player_symbol = "X" if ai_symbol == "O" else "O"
    return computer_move(board, ai_symbol, player_symbol)


# ---------------------------
# OPTIONAL CLI MODE
# ---------------------------

def print_board(board):
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")


def player_move(board, position, c):
    if board[position-1] == " ":
        board[position-1] = c
        return True
    return False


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
                print("Invalid input.")
                continue
        except ValueError:
            print("Enter valid number.")
            continue

        if not player_move(board, pos, ch):
            print("Position taken.")
            continue

        print_board(board)

        if check_winner(board) == ch:
            print("You win!")
            break
        if check_draw(board):
            print("Draw!")
            break

        computer_move(board, ch2, ch)
        print("Computer moved:")
        print_board(board)

        if check_winner(board) == ch2:
            print("Computer wins!")
            break
        if check_draw(board):
            print("Draw!")
            break