import chess
import numpy as np

from .opening import play_opening
from .minimax import minimax
from .book_tools import polyglot_move


def get_move(board, depth):
    #new opening perfect
    book_move = polyglot_move(board)
    if book_move is not None:
        print("BOOK MOVE (POLYGLOT):", book_move.uci(), flush=True)
        return book_move.uci()
    #

  
    opening_move = play_opening(board)
    if opening_move:
        print("PLAYING OPENING MOVE: ", opening_move)
        return opening_move
    
    top_move = None

    # Opposite of our minimax
    if board.turn == chess.WHITE:
      top_eval = -np.inf
    else:
      top_eval = np.inf

    for move in board.legal_moves:
        board.push(move)

        # WHEN WE ARE BLACK, WE WANT TRUE AND TO GRAB THE SMALLEST VALUE
        eval = minimax(board, depth - 1, -np.inf, np.inf, board.turn)

        board.pop()

        if board.turn == chess.WHITE:
            if eval > top_eval:
                top_move = move
                top_eval = eval
        else:
            if eval < top_eval:
                top_move = move
                top_eval = eval

    print("CHOSEN MOVE:", top_move.uci(), "WITH EVAL:", top_eval)
    return top_move.uci()
