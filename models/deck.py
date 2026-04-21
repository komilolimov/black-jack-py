import random
from typing import List
from models.card import Card, Suit, Rank

class Deck:
    def __init__(self) -> None:
        self.cards: List[Card] = [Card(suit, rank) for suit in Suit for rank in Rank]

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def deal(self) -> Card:
        if not self.cards:
            raise ValueError("All cards have been dealt")
        return self.cards.pop()

    def __len__(self) -> int:
        return len(self.cards)