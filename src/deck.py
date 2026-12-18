import random

from src.card import Card

SUITS = ["Spades", "Hearts", "Diamonds", "Clubs"]
RANKS = [
    {"name": "A", "value": 11},
    {"name": "2", "value": 2},
    {"name": "3", "value": 3},
    {"name": "4", "value": 4},
    {"name": "5", "value": 5},
    {"name": "6", "value": 6},
    {"name": "7", "value": 7},
    {"name": "8", "value": 8},
    {"name": "9", "value": 9},
    {"name": "10", "value": 10},
    {"name": "J", "value": 10},
    {"name": "Q", "value": 10},
    {"name": "K", "value": 10},
]


class Deck:
    def __init__(self):
        self.cards = []

        for suit in SUITS:
            for rank in RANKS:
                self.cards.append(Card(suit, rank["name"], rank["value"]))

    def shuffle(self):
        if len(self.cards) > 1:
            random.shuffle(self.cards)

    def deal(self, number):
        cards_dealt = []
        for _ in range(number):
            if len(self.cards) > 0:
                cards_dealt.append(self.cards.pop())
        return cards_dealt
