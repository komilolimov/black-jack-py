from models.deck import Deck
from models.player import Player, Hand
from views.cli_view import CLIView

class GameController:
    def __init__(self, player_name: str) -> None:
        self.player = Player(player_name)
        self.dealer_hand = Hand()
        self.deck = Deck()
        self.view = CLIView()
        self.current_bet = 0

    def play(self) -> None:
        self.view.display_welcome()
        playing = True
        
        while playing and self.player.balance > 0:
            self.setup_round()
            self.view.display_hands(self.player.hand, self.dealer_hand, hide_dealer_card=True)
            
            player_busted = self.player_turn()
            
            if not player_busted:
                self.dealer_turn()
                self.determine_winner()
            
            if self.player.balance <= 0:
                self.view.display_message("Game over! You are out of funds.")
                break
                
            play_again = input("Play again? (Y/N): ").upper()
            if play_again != 'Y':
                playing = False

    def setup_round(self) -> None:
        self.deck = Deck()
        self.deck.shuffle()
        self.player.reset_hand()
        self.dealer_hand = Hand()
        
        self.current_bet = self.view.get_bet(self.player.balance)
        self.player.place_bet(self.current_bet)
        
        self.player.hand.add_card(self.deck.deal())
        self.dealer_hand.add_card(self.deck.deal())
        self.player.hand.add_card(self.deck.deal())
        self.dealer_hand.add_card(self.deck.deal())

    def player_turn(self) -> bool:
        while self.player.hand.value < 21:
            action = self.view.get_player_action()
            if action == 'H':
                self.player.hand.add_card(self.deck.deal())
                self.view.display_hands(self.player.hand, self.dealer_hand, hide_dealer_card=True)
                if self.player.hand.value > 21:
                    self.view.display_message("Player Busts! Dealer Wins.")
                    return True
            else:
                break
        return False

    def dealer_turn(self) -> None:
        self.view.display_message("Dealer's Turn:")
        self.view.display_hands(self.player.hand, self.dealer_hand, hide_dealer_card=False)
        
        while self.dealer_hand.value < 17:
            self.dealer_hand.add_card(self.deck.deal())
            self.view.display_hands(self.player.hand, self.dealer_hand, hide_dealer_card=False)

    def determine_winner(self) -> None:
        player_val = self.player.hand.value
        dealer_val = self.dealer_hand.value

        if dealer_val > 21:
            self.view.display_message("Dealer Busts! Player Wins.")
            self.player.win_bet(self.current_bet)
        elif dealer_val > player_val:
            self.view.display_message("Dealer Wins.")
        elif dealer_val < player_val:
            self.view.display_message("Player Wins!")
            self.player.win_bet(self.current_bet)
        else:
            self.view.display_message("It's a Push!")
            self.player.push_bet(self.current_bet)