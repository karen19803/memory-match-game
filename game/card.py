
from enum import Enum, auto


class CardState(Enum):
    HIDDEN = auto()
    REVEALED = auto()
    MATCHED = auto()


class Card:
    def __init__(self, value):
        self.value = value
        self.state = CardState.HIDDEN

    def reveal(self):
        if self.state != CardState.HIDDEN:
            raise ValueError("Only hidden cards can be revealed.")

        self.state = CardState.REVEALED

    def hide(self):
        if self.state != CardState.REVEALED:
            raise ValueError("Only revealed cards can be hidden.")

        self.state = CardState.HIDDEN

    def match(self):
        if self.state != CardState.REVEALED:
            raise ValueError("Only revealed cards can be matched.")

        self.state = CardState.MATCHED
