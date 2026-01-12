This folder contains the custom chess engine used by the Lichess bot.

## Engine overview

The bot selects moves using the following priority:

1. Polyglot opening book
Uses a professional opening database (book.bin) to instantly play strong opening moves.

2. Custom CSV openings
If the position is not found in the Polyglot book, the bot checks a small custom opening database (openings.csv).

3. Minimax search
If no opening move is available, the bot calculates the best move using a minimax algorithm with evaluation.

## File description

- main.py
Main engine logic. Chooses which move to play (opening book → CSV opening → minimax).

- book_tools.py
Loads and reads the Polyglot opening book (book.bin).

- books/book.bin
Polyglot opening book containing strong opening moves.

- opening.py
Logic for selecting opening moves from openings.csv.

- openings.csv
Custom opening database (fallback if the Polyglot book has no move).

- minimax.py
Minimax search algorithm used to calculate moves in non-opening positions.

- eval.py
Board evaluation function (material + positional evaluation).

- material.py
Piece values used in evaluation.

- positions.py
Piece-square tables for positional evaluation.

## How the engine works

At each move, the engine:

1. Tries to play a move from the Polyglot opening book

2. Falls back to a custom CSV opening

3. Otherwise calculates the best move using minimax search