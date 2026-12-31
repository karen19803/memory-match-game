from game.board import Board
from game.game_engine import GameEngine


def create_game(difficulty):
    board = Board.create_for_difficulty(difficulty)
    engine = GameEngine(board, difficulty)

    return engine