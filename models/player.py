from typing import List
from models.card import Card

class Hand:
    def __init__(self) -> None:
        self.cards: List[Card] = []
        self.value: int = 0
        self.aces: int = 0

    def add_card(self, card: Card) -> None:
        self.cards.append(card)
        self.value += card.rank.value
        if card.rank.name == "ACE":
            self.aces += 1
        self.adjust_for_ace()

    def adjust_for_ace(self) -> None:
        while self.value > 21 and self.aces:
            self.value -= 10
            self.aces -= 1

class Player:
    def __init__(self, name: str, balance: int = 100) -> None:
        self.name = name
        self.balance = balance
        self.hand = Hand()

    def place_bet(self, amount: int) -> None:
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def win_bet(self, amount: int) -> None:
        self.balance += amount * 2

    def push_bet(self, amount: int) -> None:
        self.balance += amount

    def reset_hand(self) -> None:
        self.hand = Hand()