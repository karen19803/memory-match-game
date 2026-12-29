
from enum import Enum, auto

from game.card import CardState


class MoveResult(Enum):
    FIRST_CARD = auto()
    MATCH = auto()
    MISMATCH = auto()
    INVALID = auto()


class GameEngine:
    def __init__(self, board):
        self.board = board
        self.selected_cards = []
        self.attempts = 0
        self.matched_pairs = 0
        self.is_game_over = False
        self.mismatch_pending = False

    def select_card(self, index):
        if self.is_game_over or self.mismatch_pending:
            return MoveResult.INVALID

        if index < 0 or index >= len(self.board.cards):
            return MoveResult.INVALID

        card = self.board.cards[index]

        if card.state != CardState.HIDDEN:
            return MoveResult.INVALID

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
