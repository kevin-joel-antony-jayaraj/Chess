"""Core move-validation logic.

This is the piece that actually enforces the rules of chess, on top of the
raw move-generation that python-chess gives us for free. Everything else
in this app (routes, templates, eventually WebSockets) just calls into
this and reacts to what it returns.

YOUR TASK: implement attempt_move() below.
"""

from dataclasses import dataclass

import chess


@dataclass
class MoveResult:
    ok: bool
    error: str | None = None
    is_check: bool = False
    is_checkmate: bool = False
    is_stalemate: bool = False
    turn: str | None = None  # "white" or "black" — whose turn is it now


def attempt_move(board: chess.Board, move_uci: str) -> MoveResult:
    """Try to apply a move (given in UCI notation, e.g. "e2e4", or "e7e8q"
    for a promotion) to `board`.

    Requirements:
    - If `move_uci` isn't even parseable as a move, return a MoveResult
      with ok=False and a useful error message. Don't let an exception
      escape this function — the caller (the route handler) shouldn't
      have to know about python-chess's internals.
    - If it parses but isn't legal in the current position (wrong turn,
      piece can't move there, leaves king in check, etc.), also return
      ok=False with an error. IMPORTANT: do not mutate `board` in this
      case — a rejected move should leave the game state untouched.
    - If it's legal, actually apply it to `board` (board is mutated
      in place — that's intentional, the caller already has the
      reference it needs), then return ok=True with is_check /
      is_checkmate / is_stalemate / turn populated based on the
      *resulting* position.

    Hints:
    - chess.Move.from_uci() parses a UCI string into a chess.Move — it
      can raise chess.InvalidMoveError on garbage input.
    - `move in board.legal_moves` tells you if a parsed move is actually
      legal right now (careful: a syntactically valid move can still be
      illegal, e.g. moving into check).
    - board.push(move) applies it.
    - After pushing, board.is_check() / board.is_checkmate() /
      board.is_stalemate() and board.turn (chess.WHITE / chess.BLACK)
      tell you the new state.
    """
    raise NotImplementedError("TODO: implement attempt_move")
