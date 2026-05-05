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
