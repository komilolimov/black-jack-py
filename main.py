from controllers.game import GameController

def main() -> None:
    game = GameController(player_name="Player 1")
    game.play()

if __name__ == "__main__":
    main()