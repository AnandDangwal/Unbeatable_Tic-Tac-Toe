import random
import time


def player_move(board):
    valid_pos = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    while True:
        pos = int(input('Enter the position (1-9): '))
        if pos not in valid_pos:
            print('Invalid inputs!')
            continue

        row, col = (pos-1)//3 , (pos-1)%3

        if board[row][col] != ' ':
            print('That space is already occupied!')
            continue

        return row, col

def get_winning_or_blocking(board, mark):
    lines = [
        [(0, 0), (0, 1), (0, 2)], [(1, 0), (1, 1), (1, 2)], [(2, 0), (2, 1), (2, 2)],
        # Columns
        [(0, 0), (1, 0), (2, 0)], [(0, 1), (1, 1), (2, 1)], [(0, 2), (1, 2), (2, 2)],
        # Diagonals
        [(0, 0), (1, 1), (2, 2)], [(0, 2), (1, 1), (2, 0)]
    ]

    for line in lines:
        markers = [board[r][c] for r, c in line]
        if markers.count(mark) == 2 and markers.count(' ') == 1:
            return [(r, c) for r, c in line if board[r][c] == ' '][0]
    return None

def computer_move(board, comp_marker, human_marker):

    move = get_winning_or_blocking(board, comp_marker)
    if move:
        return move

    move = get_winning_or_blocking(board, human_marker)
    if move:
        return move

    if board[1][1] == ' ':
        return 1, 1

    diagonals = [(0,0), (0,2), (2,0), (2,2)]
    avd = [(r,c) for r,c in diagonals if board[r][c] == ' ']
    if avd:
        return random.choice(avd)

    sides = [(0,1), (1,0), (2,1), (1,2)]
    avs = [(r, c) for r, c in sides if board[r][c] == ' ']
    if avs:
        return random.choice(avs)

    return None

def check_for_win(board, mark):
    return (
        #Rows wise.
        board[0][0] == board[0][1] == board[0][2] == mark or
        board[1][0] == board[1][1] == board[1][2] == mark or
        board[2][0] == board[2][1] == board[2][2] == mark or

        #Columns wise.
        board[0][0] == board[1][0] == board[2][0] == mark or
        board[0][1] == board[1][1] == board[2][1] == mark or
        board[0][2] == board[1][2] == board[2][2] == mark or

        #Digonals wise.
        board[0][0] == board[1][1] == board[2][2] == mark or
        board[0][2] == board[1][1] == board[2][0] == mark
    )

def display_board(board):
    return (f'{board[0][0]}  |  {board[0][1]}  |  {board[0][2]}\n'
            f'---  ---  ---\n'
            f'{board[1][0]}  |  {board[1][1]}  |  {board[1][2]}\n'
            f'---  ---  ---\n'
            f'{board[2][0]}  |  {board[2][1]}  |  {board[2][2]}')

def human_vs_computer_tic_tac_toe():
    current_board = [[' ' for _ in range(0,3)] for _ in range(0, 3)]

    player_mark = input('choose your mark (X/O): ').upper()
    comp_mark = 'O' if player_mark == 'X' else 'X'
    print(f'Player mark: {player_mark}')
    print(f'Computer mark: {comp_mark}')

    players = [('Addy', player_mark, 'Human'), ('The robot ronan', comp_mark, 'Computer')]
    moves = 0
    print(display_board(current_board))

    while moves < 9:
        player_name, mark, species = players[moves % 2]
        print(f"{player_name} turn, with '{mark}' mark")

        if species == 'Human':
            row, col = player_move(current_board)
        else:
            time.sleep(0.5)
            row, col = computer_move(current_board, comp_mark, player_mark)

        current_board[row][col] = mark
        print(display_board(current_board))

        if check_for_win(current_board, mark):
            print(f'{player_name} wins!')
            return

        moves += 1

    print("It's a Tie!")

human_vs_computer_tic_tac_toe()
