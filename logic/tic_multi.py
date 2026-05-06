# ---------------------------
# CORE FUNCTIONS (API READY)
# ---------------------------

def player_move(board, position, symbol):
    """Apply move if valid (position: 0–8)"""
    if board[position] == " ":
        board[position] = symbol
        return True
    return False


def check_winner(board):
    win_conditions = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for cond in win_conditions:
        if board[cond[0]] == board[cond[1]] == board[cond[2]] != " ":
            return board[cond[0]]
    return None


def check_draw(board):
    return " " not in board


# ---------------------------
# MAIN FUNCTION FOR BACKEND
# ---------------------------

def play_move(board, position, symbol):
    """
    Apply one move and return game state
    """

    # ❌ invalid move
    if not player_move(board, position, symbol):
        return {
            "valid": False,
            "board": board,
            "winner": None,
            "draw": False
        }

    # ✅ valid move
    winner = check_winner(board)
    draw = check_draw(board)

    return {
        "valid": True,
        "board": board,
        "winner": winner,
        "draw": draw
    }