from src.clear_screen import clear_screen
from src.hand import Hand


class Table:
    def __init__(
        self, game_number: int, games_to_play: int, dealer_hand: Hand, player_hand: Hand
    ) -> None:
        self.game_number = game_number
        self.games_to_play = games_to_play
        self.dealer_hand = dealer_hand
        self.player_hand = player_hand

    def display_table(self, game_end_message: str) -> None:
        clear_screen()
        show_all_dealer_cards = bool(game_end_message)
        number_of_asterisks = 15
        print()
        print(f"Game {self.game_number} of {self.games_to_play}")
        print("*" * number_of_asterisks)
        self.dealer_hand.display(show_all_dealer_cards=show_all_dealer_cards)
        print()
        self.player_hand.display()
        print("*" * number_of_asterisks)
        if game_end_message:
            print(game_end_message)
            input("Press return to continue.")
