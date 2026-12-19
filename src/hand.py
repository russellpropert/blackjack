from src.card import Card


class Hand:
    def __init__(self, *, is_dealer: bool = False) -> None:
        self.cards: list[Card] = []
        self.is_dealer = is_dealer

    def add_cards(self, cards: list[Card]) -> None:
        self.cards.extend(cards)

    def get_value(self) -> int:
        value = sum(card.value for card in self.cards)
        aces = sum(card.rank == "A" for card in self.cards)
        while aces and value > 21:
            value -= 10
            aces -= 1
        return value

    def is_blackjack(self) -> bool:
        return self.get_value() == 21 and len(self.cards) == 2

    def is_21(self) -> bool:
        return self.get_value() == 21 and len(self.cards) > 2

    def is_bust(self) -> bool:
        return self.get_value() > 21

    def display(self, *, show_all_dealer_cards: bool = False) -> None:
        print(f"""{"Dealer's" if self.is_dealer else "Your"} hand:""")
        for index, card in enumerate(self.cards):
            if index == 0 and self.is_dealer and not show_all_dealer_cards:
                print("Hidden")
            else:
                print(card)
        if not self.is_dealer or show_all_dealer_cards:
            print(f"Value: {self.get_value()}")
