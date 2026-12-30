
from enum import Enum, auto

from game.card import CardState
from game.difficulty import Difficulty
from game.scoring import calculate_score

import time

class MoveResult(Enum):
    FIRST_CARD = auto()
    MATCH = auto()
    MISMATCH = auto()
    INVALID = auto()


class GameEngine:
    def __init__(self, board, difficulty):
        self.board = board
        self.difficulty = difficulty

        self.selected_cards = []
        self.attempts = 0
        self.matched_pairs = 0
        self.is_game_over = False
        self.mismatch_pending = False

        self.start_time = None
        self.end_time = None
        self.final_score = None

    def select_card(self, index):
        if self.is_game_over or self.mismatch_pending:
            return MoveResult.INVALID

        if index < 0 or index >= len(self.board.cards):
            return MoveResult.INVALID

        card = self.board.cards[index]

        if card.state != CardState.HIDDEN:
            return MoveResult.INVALID

        if self.start_time is None:
            self.start_time = time.monotonic()
        card.reveal()
        self.selected_cards.append(index)

        if len(self.selected_cards) == 1:
            return MoveResult.FIRST_CARD

        self.attempts += 1

        first = self.board.cards[self.selected_cards[0]]
        second = self.board.cards[self.selected_cards[1]]

        if first.value == second.value:
            first.match()
            second.match()

            self.matched_pairs += 1
            self.selected_cards.clear()

            if self.matched_pairs == len(self.board.cards) // 2:
                self.is_game_over = True
                self.end_time = time.monotonic()
                self.final_score = self.get_current_score()

            return MoveResult.MATCH

        self.mismatch_pending = True
        return MoveResult.MISMATCH

    def hide_mismatched_cards(self):
        if not self.mismatch_pending:
            return

        for index in self.selected_cards:
            self.board.cards[index].hide()

        self.selected_cards.clear()
        self.mismatch_pending = False

    def get_elapsed_time(self):
        if self.start_time is None:
            return 0

        current_time = self.end_time

        if current_time is None:
            current_time = time.monotonic()

        return max(0, int(current_time - self.start_time))

    def get_current_score(self):
        elapsed_time = self.get_elapsed_time()

        return calculate_score(
            self.matched_pairs,
            self.attempts,
            elapsed_time,
            self.difficulty
        )