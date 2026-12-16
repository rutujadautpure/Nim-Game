# Nim Game

A desktop version of the classic Nim stone-removal game, built with Python and Tkinter.

## Features

- Clean, card-based interface with a visual display of each pile.
- Select a pile with a click, then choose the number of stones to remove using on-screen buttons — no typing required.
- Play against a computer opponent powered by minimax with alpha-beta pruning.
- Live turn and remaining-stone indicators.
- New Game control to reset the board.

## How to play

1. Run the application with `python app.py`.
2. Select one of the four piles (the starting piles contain 1, 3, 4, and 5 stones).
3. Choose one of the available remove buttons to take that many stones from the selected pile.
4. The computer makes its move automatically.
5. The player who removes the final stone wins.

## Requirements

- Python 3
- Tkinter (usually included with the standard Python installation)
