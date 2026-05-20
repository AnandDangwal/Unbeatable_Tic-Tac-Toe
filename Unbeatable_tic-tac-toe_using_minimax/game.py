from player import HumanPlayer, ComputerPlayer, GeniusComputerPlayer

class TicTicToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.current_winner = None

    def display_board(self):
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print(' | '.join(row))

    @staticmethod
    def print_board_nums():
        numbers_board = [[str(j+1) for j in range(i*3,(i+1)*3)] for i in range(3)]
        for row in numbers_board:
            print(' | '.join(row))


    def available_moves(self):
        return [i+1 for i, spot in enumerate(self.board) if spot == ' ']

    def empty_squares(self):
        return ' ' in self.board

    def num_of_empty_squares(self):
        return self.board.count(' ')

    def make_move(self, square, letter):
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter

            return True
        return False

    def winner(self, square, letter):
        row_index = square//3
        row = self.board[row_index*3: (row_index+1)*3]
        if all(spot == letter for spot in row):
            return True

        col_index = square % 3
        col = [self.board[col_index + i*3] for i in range(3)]
        if all(spot == letter for spot in col):
            return True

        if square % 2 == 0:
            d1 = [self.board[i] for i in [0,4,8]]
            d2 = [self.board[i] for i in [2,4,6]]

            if all(spot == letter for spot in d1):
                return True
            if all(spot == letter for spot in d2):
                return True
        return False

def play(game, x_player, o_player, print_game=True):
    if print_game:
        game.print_board_nums()

    letter = 'X'
    while game.empty_squares():
        if letter == 'X':
            square = x_player.get_move(game)
        else:
            square = o_player.get_move(game)

        if game.make_move(square-1,letter):
            if print_game:
                print(letter + f'\'s make a move at square {square}')
                game.display_board()
                print()

            if game.current_winner:
                if print_game:
                    print(letter + ' wins!')
                return

            letter = 'O' if letter == 'X' else 'X'

    if print_game:
        print('It\'s a tie!')


if __name__ == '__main__':
    x_player = HumanPlayer('X')
    o_player = GeniusComputerPlayer('O')
    t = TicTicToe()
    play(t, x_player, o_player,print_game=True)