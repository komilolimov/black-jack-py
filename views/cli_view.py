from models.player import Hand, Player

class CLIView:
    @staticmethod
    def display_welcome() -> None:
        print("Welcome to Blackjack!")

    @staticmethod
    def get_bet(balance: int) -> int:
        while True:
            try:
                bet = int(input(f"Your balance is ${balance}. Enter your bet: "))
                if 0 < bet <= balance:
                    return bet
                print("Invalid bet amount.")
            except ValueError:
                print("Please enter a valid number.")

    @staticmethod
    def display_hands(player_hand: Hand, dealer_hand: Hand, hide_dealer_card: bool = True) -> None:
        print("\n--- Dealer's Hand ---")
        if hide_dealer_card:
            print("<Hidden Card>")
            for card in dealer_hand.cards[1:]:
                print(card)
        else:
            for card in dealer_hand.cards:
                print(card)
            print(f"Value: {dealer_hand.value}")

        print("\n--- Your Hand ---")
        for card in player_hand.cards:
            print(card)
        print(f"Value: {player_hand.value}\n")

    @staticmethod
    def get_player_action() -> str:
        while True:
            action = input("Do you want to (H)it or (S)tand? ").upper()
            if action in ['H', 'S']:
                return action
            print("Invalid input. Please enter 'H' or 'S'.")

    @staticmethod
    def display_message(message: str) -> None:
        print(f"\n{message}\n")