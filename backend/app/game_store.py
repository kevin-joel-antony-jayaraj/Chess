"""In-memory game storage for Phase 1.

This is deliberately dumb: a dict living in process memory. It disappears
on server restart and won't work if you ever run more than one worker
process. That's fine for now — Phase 2 swaps this for Postgres without
touching the routes or chess logic, which is the point of keeping the
store behind a small function interface.
"""

import uuid

import chess

_games: dict[str, chess.Board] = {}


def create_game() -> str:
    game_id = uuid.uuid4().hex[:8]
    _games[game_id] = chess.Board()
    return game_id


def get_game(game_id: str) -> chess.Board | None:
    return _games.get(game_id)
