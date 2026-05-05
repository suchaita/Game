# Tic Tac Toe Game Suite

A collection of Tic Tac Toe game implementations with different difficulty levels and game modes.

## Project Overview

This suite contains four variations of the classic Tic Tac Toe game, each featuring different AI difficulty levels and gameplay modes:

| File | Mode | Difficulty | Description |
|------|------|-----------|-------------|
| `tic_tac_toe.py` | Player vs Computer | Easy | Random AI moves |
| `tic_med.py` | Player vs Computer | Medium | Smart AI (win/block/random) |
| `tic_hard.py` | Player vs Computer | Hard | Minimax AI (unbeatable) |
| `tic_multi.py` | Player vs Player | N/A | Two-player mode |

---

## Game Features

### Core Mechanics
- **3x3 Board**: Standard Tic Tac Toe grid
- **Win Conditions**: Three in a row, column, or diagonal
- **Draw Detection**: Game ends when board is full with no winner
- **Input Validation**: Positions range from 1-9

### Board Layout
```
1 | 2 | 3
--+---+--
4 | 5 | 6
--+---+--
7 | 8 | 9
```

---

## Game Modes

### 1. Easy Mode (`tic_tac_toe.py`)
**AI Strategy**: Random moves

The computer selects any available position at random. This is the easiest difficulty and suitable for beginners.

**Key Functions**:
- `computer_move()`: Selects random available position

---

### 2. Medium Mode (`tic_med.py`)
**AI Strategy**: Three-tier approach

The computer follows this priority:
1. **Win**: If computer has 2 in a row, complete the line
2. **Block**: If player has 2 in a row, block them
3. **Random**: Otherwise, pick a random position

**Key Functions**:
- `computer_move(c2, ch)`: Smart move selection with win/block/random logic

---

### 3. Hard Mode (`tic_hard.py`)
**AI Strategy**: Minimax Algorithm

The computer uses the Minimax algorithm to evaluate every possible game state recursively:
- **Maximizing**: Computer tries to maximize score (+1 for win, 0 for draw, -1 for loss)
- **Minimizing**: Player tries to minimize computer's score
- Result: **Unbeatable AI** (best case: draw)

**Key Functions**:
- `minimax(is_maximizing, ai_symbol, player_symbol)`: Recursive game tree evaluation
- `computer_move(ai_symbol, player_symbol)`: Selects optimal move using minimax scores

---

### 4. Multiplayer Mode (`tic_multi.py`)
**Mode**: Player vs Player

Two human players alternate turns. Game tracks move count to determine whose turn it is.

**Key Variables**:
- `d1`: Player-1 move counter
- `d2`: Player-2 move counter

---

## Common Functions

All games share these utility functions:

### `print_board()`
Displays the current state of the 3x3 board with positions 1-9.

### `player_move(position, c)`
- **Parameters**: 
  - `position` (1-9): Board position
  - `c`: Player symbol (X or O)
- **Returns**: True if valid move, False otherwise

### `check_winner()`
Evaluates all 8 win conditions (3 rows, 3 columns, 2 diagonals).
- **Returns**: Winner symbol (X/O) or None

### `check_draw()`
Checks if board is full.
- **Returns**: True if draw, False otherwise

---

## How to Play

### General Instructions
1. Run any game file: `python tic_tac_toe.py` (or tic_med, tic_hard, tic_multi)
2. Choose your symbol (X or O) - note: X always goes first
3. Enter positions 1-9 when prompted
4. Game ends when someone wins or board fills up

### Example Game Flow
```
Welcome to Tic Tac Toe!
  |   |  
--+---+--
  |   |  
--+---+--
  |   |  

Make your choice (X/O): X
Enter your move (1-9): 5  # Player takes center

 | | 
--+---+--
 | X | 
--+---+--
 | | 

Computer moved:
 | O | 
--+---+--
 | X | 
--+---+--
 | | 
...
```

---

## Algorithm Comparison

| Feature | Easy | Medium | Hard | Multi |
|---------|------|--------|------|-------|
| AI Type | Random | Heuristic | Minimax | N/A |
| Difficulty | ⭐ | ⭐⭐ | ⭐⭐⭐ | Varies |
| Speed | Fast | Fast | Slower | N/A |
| Winnable | Yes | Possible | No* | Yes |

*Hard mode can only be beaten by forcing a draw (Minimax ensures optimal play)

---

## Technical Details

### Board Representation
- List of 9 elements: `[" ", " ", " ", " ", " ", " ", " ", " ", " "]`
- Index mapping: position N → board[N-1]
- Symbols: "X" for player, "O" for computer/player2

### Win Conditions
```python
[
    [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
    [0, 4, 8], [2, 4, 6]              # diagonals
]
```

### Minimax Scoring
- **+1**: AI wins (maximizing player wins)
- **0**: Draw
- **-1**: Player wins (minimizing player wins)

---

## Requirements

- Python 3.6+
- Standard library only (random module)

---

## File Summary

| File | Lines | Key Algorithm |
|------|-------|----------------|
| tic_tac_toe.py | ~85 | Random selection |
| tic_med.py | ~111 | Win/Block/Random heuristic |
| tic_hard.py | ~125 | Minimax recursion |
| tic_multi.py | ~95 | Turn-based validation |

---

## Usage Examples

```bash
# Play against easy AI
python tic_tac_toe.py

# Play against medium AI
python tic_med.py

# Play against unbeatable AI
python tic_hard.py

# Play against another player
python tic_multi.py
```

---

## Notes

- All games include input validation for invalid positions and non-numeric input
- The "X" player always goes first
- Comments throughout code explain logic and edge cases
- Each game is self-contained and can run independently

