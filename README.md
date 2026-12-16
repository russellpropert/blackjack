# Blackjack

## Description
This was the final project for freeCodeCamp's [Python for Beginners](https://www.youtube.com/watch?v=eWRfhZUzrAc&list=PLWKjhJtqVAbnqBxcdjVGgT3uVR10bzTEB) YouTube course covering Python fundamentals.

![Screenshot of the blackjack game running in a terminal.](https://d239iudnqz2nm2.cloudfront.net/github/blackjack/readme/blackjack-screenshot.png)

## Modifications to the Original Project
GitHub for the original course code: [https://github.com/beaucarnes/course-code/blob/main/python/blackjack.py](https://github.com/beaucarnes/course-code/blob/main/python/blackjack.py)

- Handled having more than one ace in a hand.
- Let the dealer finish their hand when the player reaches 21 instead of ending the round.
- Added a Table class for displaying the hands on screen.
- Added inheritance to the project by creating a ClearScreen class inherited by the Game and Table classes to clear the screen between game events.
- Added a statistics screen to the end of the game flow to see how many games the dealer and player won, how many pushes there were, and how many blackjacks the dealer and player had.
- Divided the project's classes into individual modules.

## How To Run
You will need Python 3.12 or later installed. You can download Python at [python.org](https://www.python.org/).

1. Open your terminal window.
2. Navigate to the folder you cloned this project to.
3. Type `python3 main.py`, or whatever command you use for Python (`py`, `python`).
