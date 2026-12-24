# Dessert Drop

My remake of Tetris in Python with a cute dessert theme :D I made it for my grade 11 computer science final project.

![Playing the game](gameplay.gif)

## How to play

You need Python 3 and pygame:

```
pip install pygame-ce
python FSE.py
```

Run it from inside this folder so it can find the pictures.

| Key | What it does |
| --- | --- |
| Left / Right | Move |
| Up | Rotate |
| Down | Soft drop, 10 points per row |
| Space | Hard drop, 500 points |
| C | Hold the block for later |
| Esc | Pause |

Every line you clear is worth 1000 points. Every 10 lines you go up a level and the blocks fall faster.

## How it works

The board is a 2D array of numbers. 0 is an empty square and 1 to 7 are the different blocks. The pieces are 2D arrays too, with one for each rotation. Before a piece moves, the game checks if it would hit a wall, the bottom or another block. When a row has no zeros left, it gets taken out and an empty row is added at the top.

## Credits

The blocks are from [moxica's tetromino pack](https://moxica.itch.io/tetrominoes) and I made the screens in Canva.
