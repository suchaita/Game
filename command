okay backend part / logic part done
already made a file name Game:
tic_tac_toe.py (easy mode)
tic_med.py(modarate mode)
tic_hard.py(hard mode)
tic_multi.py(2 player mode)

this what i wanted in my app as option and backend / logic part is done too 
let me give you the code so that  u can guide me what to do next to achive ui or frontend part ie the whole app of this game

tic_tac_toe.py:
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

def player_move(position,c):
    """Handles player move if the position is valid."""
    if board[position-1] == " ":
        board[position-1] = c
        return True
    else:
        print("Position already taken. Try again.")
        return False 

def computer_move(c2):
    """Computer makes a random valid move."""
    available_positions = [i for i, spot in enumerate(board) if spot == " "] #finding the blank spaces in the board and storing them in a list 
    if available_positions:
        move = random.choice(available_positions)
        board[move] = c2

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

# Example Game Loop
if __name__ == "__main__": #this ensures that the game loop runs only when the script is executed directly, not when imported as a module
    print("Welcome to Tic Tac Toe!")
    print_board()

    ch = input("Make your choice (X/O): ")
    ch2 = "O" if ch == "X" else "X"  #or [ch2 = "O" if ch == "X" else "X"] # Computer chooses the opposite symbol of the player

    while True:
        # Player move
        try:
            pos = int(input("Enter your move (1-9): "))
            if pos < 0 or pos > 9:
                print("Invalid input. Choose between 1-9.")
                continue
        except ValueError:
            print("Please enter a number between 1-9.")
            continue

        if not player_move(pos, ch):  #if the move is invalid, it will prompt the user to try again without proceeding to the computer's move and  used membership operator if none or empty space is return instead of False
            continue

        print_board()

        if check_winner() == ch:
            print("You win!")
            break
        if check_draw():
            print("It's a draw!")
            break

        # Computer move
        computer_move(ch2) 
        print("Computer moved:")
        print_board()

        if check_winner() == ch2:
            print("Computer wins!")
            break
        if check_draw():
            print("It's a draw!")
            break


tic_med.py:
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

def computer_move(c2, ch):
    """Computer makes a smart move: win > block > random."""
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]

    # 1. Check if computer can win
    for condition in win_conditions: #condition->rows indexes
        values = [board[i] for i in condition] #getting the values of the current win condition one row at a time and storing them in a list
        if values.count(c2) == 2 and values.count(" ") == 1: #if the computer has 2 in a row and the third spot is empty, then it will try to get that spot to win the game
            move = condition[values.index(" ")] #finding the index of the empty spot in the current win condition by using "values.index(" ")" and store that index in the variable "move"
            board[move ] = c2
            return

    # 2. Check if player is about to win → block
    for condition in win_conditions:
        values = [board[i] for i in condition] #getting the values of the current win condition one row at a time and storing them in a list
        if values.count(ch) == 2 and values.count(" ") == 1: #if the player has 2 in a row and the third spot is empty, then it will try to block that spot to prevent the player from winning
            move = condition[values.index(" ")] 
            board[move] = c2
            return

    # 3. Else → random move
    available_positions = [i for i, spot in enumerate(board) if spot == " "]
    if available_positions:
        move = random.choice(available_positions)
        board[move] = c2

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

# Example Game Loop
if __name__ == "__main__":
    print("Welcome to Tic Tac Toe!")
    print_board()

    ch = input("Make your choice (X/O): ")
    ch2 = "O" if ch == "X" else "O"  # Computer chooses the opposite symbol of the player

    while True:
        # Player move
        try:
            pos = int(input("Enter your move (1-9): "))
            if pos < 1 or pos > 9:
                print("Invalid input. Choose between 1-9.")
                continue
        except ValueError: #if the user enters something that cannot be converted to an integer, it will catch the ValueError and prompt the user to enter a valid number between 1-9
            print("Please enter a number between 1-9.")
            continue

        if not player_move(pos, ch): #if the move is invalid, it will prompt the user to try again without proceeding to the computer's move 
            continue

        print_board()

        if check_winner() == ch:
            print("You win!")
            break
        if check_draw():
            print("It's a draw!")
            break

        # Computer move (Level 2 AI)
        computer_move(ch2, ch)
        print("Computer moved:")
        print_board()

        if check_winner() == ch2:
            print("Computer wins!")
            break
        if check_draw():
            print("It's a draw!")
            break


tic_hard.py:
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

tic_multi.py:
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

def player_move(position,c):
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

# Example Game Loop
if __name__ == "__main__": #this ensures that the game loop runs only when the script is executed directly, not when imported as a module
    print("Welcome to Tic Tac Toe!")
    print_board()

    ch = input("Player-1 make a choice (X/O): ")
    ch2 = "O" if ch == "X" else "X"

    d1 = d2 = 0

    while True:
        # Player-1 move
        if d1 == d2: #if both players have made the same number of moves, it's player-1's turn
            try:
                pos = int(input("Player-1, enter your move (1-9): "))
                if pos < 0 or pos > 9:
                    print("Invalid input. Choose between 1-9.")
                    continue
            except ValueError:
                print("Please enter a number between 1-9.")
                continue

            if not player_move(pos, ch):  #if the move is invalid, it will prompt the user to try again without proceeding to the computer's move and  used membership operator if none or empty space is return instead of False
                continue
            d1 += 1

        print_board()

        if check_winner() == ch:
            print("Player-1 wins!")
            break
        if check_draw():
            print("It's a draw!")
            break


        # Player-2 move
        try:
            pos = int(input("Player-2, enter your move (1-9): "))
            if pos < 0 or pos > 9:
                print("Invalid input. Choose between 1-9.")
                continue
        except ValueError:
            print("Please enter a number between 1-9.")
            continue
        
        if not player_move(pos, ch2):  #if the move is invalid, it will prompt the user to try again without proceeding to the computer's move and  used membership operator if none or empty space is return instead of False
            continue
        d2 += 1

        print_board()

        if check_winner() == ch2:
            print("Player-2 wins!")
            break
        if check_draw():
            print("It's a draw!")
            break
