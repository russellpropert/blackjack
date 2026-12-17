from src.game import Game

if __name__ == "__main__":
    game = Game()
    try:
        game.play()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting")
