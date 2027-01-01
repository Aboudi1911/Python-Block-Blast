# Aboudi Blast

A block puzzle game for the desktop, written in Python with Tkinter. It is my take on Block Blast, and my first independent project, made for Advanced Higher Computing.

<img src="docs/screenshot.png" alt="The game at 1100 points, with a five-cell shape about to complete a row" width="360">

## How to play

You are given one shape at a time to place on an 8x8 grid. Hover over the grid to see where the shape would land: light blue means it fits, pink means it doesn't. Click to place it.

Filling a whole row or column clears it and scores 100 points. The game ends when the current shape fits nowhere, then your score is saved and the top ten open in your browser.

## Run it

You need Python 3 with Tkinter, which the installers from [python.org](https://www.python.org/downloads/) include. There is nothing else to install.

```
git clone https://github.com/Aboudi1911/Python-Block-Blast.git
cd Python-Block-Blast
python Mainframe.py
```

On Debian or Ubuntu, Tkinter is a separate package: `sudo apt install python3-tk`. On macOS and Linux the command may be `python3`.

## How it works

| File | What it does |
| --- | --- |
| `Mainframe.py` | The window, the grid, placing shapes, clearing lines and ending the game |
| `Shapes.py` | Picks a random shape, with some shapes more likely than others |
| `Highscores.py` | Loads, sorts and saves the top ten in a CSV file, with an insertion sort written by hand |
| `WebInput.py` | Turns the scores into a web page and opens it |

- The grid is a 2D array, and a shape is a list of coordinates. Placing a shape, previewing it and checking for game over all use the same two functions: one works out which cells the shape would cover, the other checks that they are free.
- Full rows and columns are marked first and cleared afterwards, so one shape can complete both at once and score for each.
- Comments such as `FR7` and `EU4` refer to the project's functional and end-user requirements.

## Tests

```
python -m unittest
```

The tests cover placement, line clearing, game over, the shapes and the high score table.

## History

I uploaded the original in March 2025. In January 2027 I tidied it up with help from Claude, which fixed bugs, added replay after game over, and wrote the tests and this README.
