import math
import random
import time


class Player:
    def __init__(self, letter):
        self.letter = letter
    def move(self, game):
        pass


class ComputerPlayer(Player):
    def __init__(self, letter):
        super().__int__(letter)

    def get_move(self, game):
        square = random.choice(game.available_moves())
        return square

class HumanPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        valid_squares = False
        val = None
        while not valid_squares:
            square = input(self.letter + '\'s turn. Input move (1-9): ')
            try:
                val = int(square)
                if val not in game.available_moves():
                    raise ValueError
                valid_squares = True
            except ValueError:
                print('Invalid input!')

        return val

class GeniusComputerPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        if len(game.available_moves()) == 9:
            square = random.choice(game.available_moves())
        else:
            square = self.minimax(game, self.letter)['position']

        return square

    def minimax(self, state, player):
        max_player = self.letter
        other_player = 'O' if player == 'X' else 'X'

        if state.current_winner == other_player:
            return {
                'position': None,
                'score': 1 * (state.num_of_empty_squares() + 1) if other_player == max_player else - 1 * (
                    state.num_of_empty_squares() + 1)
            }

        elif not state.empty_squares():
            return {'position': None, 'score': 0}

        if player == max_player:
            best = {'position': None, 'score': -math.inf}
        else:
            best = {'position': None, 'score': math.inf}


        for  possible_move in state.available_moves():
            state.make_move(possible_move-1, player)

            sim_score = self.minimax(state, other_player)

            state.board[possible_move-1] = ' '
            state.current_winner = None
            sim_score['position'] = possible_move

            if player == max_player:
                if sim_score['score'] > best['score']:
                    best = sim_score
            else:
                if sim_score['score'] < best['score']:
                    best = sim_score

        return best









