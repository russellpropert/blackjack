import io
import unittest
from contextlib import redirect_stdout

from src.card import Card
from src.deck import RANKS
from src.hand import Hand

RANK_VALUES = {rank["name"]: rank["value"] for rank in RANKS}


def make_hand(*ranks: str, is_dealer: bool = False) -> Hand:
    hand = Hand(is_dealer=is_dealer)
    hand.add_cards([Card("Hearts", rank, RANK_VALUES[rank]) for rank in ranks])
    return hand


class TestGetValue(unittest.TestCase):
    def test_ace_and_queen_is_21(self) -> None:
        self.assertEqual(make_hand("A", "Q").get_value(), 21)

    def test_two_aces_and_nine(self) -> None:
        self.assertEqual(make_hand("A", "A", "9").get_value(), 21)

    def test_three_aces_and_king(self) -> None:
        self.assertEqual(make_hand("A", "A", "A", "K").get_value(), 13)

    def test_ace_five_and_king(self) -> None:
        self.assertEqual(make_hand("A", "5", "K").get_value(), 16)


class TestIsBlackjack(unittest.TestCase):
    def test_ace_and_king_is_blackjack(self) -> None:
        self.assertTrue(make_hand("A", "K").is_blackjack())

    def test_three_sevens_is_not_blackjack(self) -> None:
        self.assertFalse(make_hand("7", "7", "7").is_blackjack())


class TestIsBust(unittest.TestCase):
    def test_king_queen_and_five_is_bust(self) -> None:
        self.assertTrue(make_hand("K", "Q", "5").is_bust())

    def test_king_and_queen_is_not_bust(self) -> None:
        self.assertFalse(make_hand("K", "Q").is_bust())


class TestIs21(unittest.TestCase):
    def test_three_sevens_is_21(self) -> None:
        self.assertTrue(make_hand("7", "7", "7").is_21())

    # Blackjack and 21 are distinct
    def test_ace_and_king_is_not_21(self) -> None:
        self.assertFalse(make_hand("A", "K").is_21())


class TestDisplay(unittest.TestCase):
    def setUp(self) -> None:
        self.output = io.StringIO()

    def test_player_hand_display(self) -> None:
        hand = make_hand("10", "K")
        with redirect_stdout(self.output):
            hand.display()
        text = self.output.getvalue()
        self.assertIn("10 of Hearts", text)
        self.assertIn("K of Hearts", text)
        self.assertIn("Value: 20", text)

    def test_dealer_hand_cards_hidden(self) -> None:
        hand = make_hand("2", "K", is_dealer=True)
        with redirect_stdout(self.output):
            hand.display()
        text = self.output.getvalue()
        self.assertIn("Hidden", text)
        self.assertNotIn("2 of Hearts", text)
        self.assertIn("K of Hearts", text)
        self.assertNotIn("Value", text)

    def test_dealer_hand_show_all_cards(self) -> None:
        hand = make_hand("2", "K", "8", is_dealer=True)
        with redirect_stdout(self.output):
            hand.display(show_all_dealer_cards=True)
        text = self.output.getvalue()
        self.assertNotIn("Hidden", text)
        self.assertIn("2 of Hearts", text)
        self.assertIn("K of Hearts", text)
        self.assertIn("8 of Hearts", text)
        self.assertIn("Value: 20", text)
