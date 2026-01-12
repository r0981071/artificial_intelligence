import os
import random
import chess
import chess.polyglot

BOOK_PATH = os.path.join(os.path.dirname(__file__), "books", "book.bin")

def polyglot_move(board: chess.Board):
    """
    Return a book move (as a chess.Move) if position is in the opening book.
    Otherwise return None.
    """
    if not os.path.exists(BOOK_PATH):
        return None

    try:
        with chess.polyglot.open_reader(BOOK_PATH) as reader:
            entries = list(reader.find_all(board))
            if not entries:
                return None

            # Weighted randomness so it doesn't play the same line every time
            moves = [e.move for e in entries]
            weights = [max(1, e.weight) for e in entries]
            return random.choices(moves, weights=weights, k=1)[0]
    except Exception:
        return None
