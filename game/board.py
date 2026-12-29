import random
from game.card import Card

class Board:
    def __init__(self, values):
        self.cards = []

        for value in values:
            self.cards.append(Card(value))
            self.cards.append(Card(value))

        random.shuffle(self.cards)

    def get_cards(self):
        return self.cards
