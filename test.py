from random import randrange

# Initialize the board
board = [
    ['1', '2', '3'],
    ['4', '5', '6'],
    ['7', '8', '9']
]

def print_board():
    """Prints the current state of the board in the required format."""
    print("+-------+-------+-------+")
    for row in board:
        print("|       |       |       |")
        print("|  " + "  |  ".join(row) + "  |")
        print("|       |       |       |")
        print("+-------+-------+-------+")

def is_winner(player):
    """Checks if the player ('X' or 'O') has won."""
    # Check rows and columns
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def is_tie():
    """Checks if the board is full (tie)."""
    return all(cell in ['X', 'O'] for row in board for cell in row)

def get_free_positions():
    """Returns a list of free positions (as row, col tuples)."""
    free = []
    for i in range(3):
        for j in range(3):
            if board[i][j] not in ['X', 'O']:
                free.append((i, j))
    return free

def computer_move():
    """Computer places an 'X' randomly."""
    free = get_free_positions()
    if free:
        row, col = free[randrange(len(free))]
        board[row][col] = 'X'

def player_move():
    """Prompts the user to place an 'O'."""
    while True:
        move = input("Enter your move: ")
        if not move.isdigit():
            print("Please enter a number between 1 and 9.")
            continue
        move = int(move)
        if move < 1 or move > 9:
            print("Number must be between 1 and 9.")
            continue
        # Convert move number to row, col
        row = (move - 1) // 3
        col = (move - 1) % 3
        if board[row][col] in ['X', 'O']:
            print("That position is already occupied.")
            continue
        board[row][col] = 'O'
        break

# First move by computer in the middle
board[1][1] = 'X'

# Game loop
while True:
    print_board()

    if is_winner('X'):
        print("Computer wins!")
        break
    if is_winner('O'):
        print("You won!")
        break
    if is_tie():
        print("It's a tie!")
        break

    # Player move
    player_move()

    # Check after player's move
    if is_winner('O'):
        print_board()
        print("You won!")
        break
    if is_tie():
        print_board()
        print("It's a tie!")
        break

    # Computer move
    computer_move()
