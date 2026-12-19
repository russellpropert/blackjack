# Blackjack

## Description
This was the final project for freeCodeCamp's [Python for Beginners](https://www.youtube.com/watch?v=eWRfhZUzrAc&list=PLWKjhJtqVAbnqBxcdjVGgT3uVR10bzTEB) YouTube course covering Python fundamentals.

![Screenshot of the blackjack game running in a terminal.](https://d239iudnqz2nm2.cloudfront.net/github/blackjack/readme/blackjack-screenshot.png)

## Modifications to the Original Project
The original course code can be found [here on GitHub](https://github.com/beaucarnes/course-code/blob/main/python/blackjack.py).

- Handled having more than one ace in a hand.
- Let the dealer finish their hand when the player reaches 21 instead of ending the round.
- Added a Table class for displaying the hands on screen.
- Added a statistics screen to the end of the game to see how many games the dealer and player won, how many pushes there were, and how many blackjacks the dealer and player had.
- Divided the project's classes into individual modules.
- Added unit tests for the Hand class using the unittest module.
- Made the game exit cleanly on Ctrl+C or Ctrl+D.
- Used Ruff for linting and consistent formatting.
- Added type hints and checked with Pyright in strict mode.

## How To Run
You will need Python 3.9 or later installed. You can download Python at [python.org](https://www.python.org/).

1. Open your terminal window.
2. Navigate to the folder you cloned this project to.
3. Type `python3 main.py`, or whatever command you use for Python (`py`, `python`).

## Unit Tests
From the project's root folder, run:

```bash
python3 -m unittest -v
```

To test a single method, add `tests.test_hand.` followed by the class name from `test_hand.py`. This example tests only `get_value()`:

```bash
python3 -m unittest tests.test_hand.TestGetValue -v
```
