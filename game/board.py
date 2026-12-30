import random

from game.card import Card
from game.difficulty import Difficulty, get_difficulty_settings


class Board:
    def __init__(self, values):
        self.cards = []

        for value in values:
            self.cards.append(Card(value))
            self.cards.append(Card(value))

        random.shuffle(self.cards)

    def get_cards(self):
        return self.cards

    @classmethod
    def create_for_difficulty(cls, difficulty):
        settings = get_difficulty_settings(difficulty)

        total_cards = settings["rows"] * settings["columns"]
        pairs = total_cards // 2

        values = list(range(1, pairs + 1))

        return cls(values)