"""Game routes.

The GET routes below are plain CRUD-ish plumbing (create a game, render
its board) — scaffolded for you. The POST move route is the one real
API endpoint in this app and it's yours to write: it's where HTTP meets
your chess_logic module.
"""

import chess
from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app import chess_logic, game_store

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/games/new")
def new_game():
    game_id = game_store.create_game()
    return RedirectResponse(url=f"/games/{game_id}", status_code=303)


@router.get("/games/{game_id}")
def view_game(request: Request, game_id: str):
    board = game_store.get_game(game_id)
    if board is None:
        raise HTTPException(status_code=404, detail="No such game")
    return templates.TemplateResponse(
        request,
        "board.html",
        {"game_id": game_id, "rows": _board_to_rows(board), "board": board},
    )


def _board_to_rows(board):
    """Turn a chess.Board into an 8x8 grid of unicode symbols for the
    template, ranks 8 down to 1 (so it renders with white at the bottom,
    matching how a physical board looks from white's side)."""
    rows = []
    for rank in range(7, -1, -1):
        row = []
        for file in range(8):
            square = chess.square(file, rank)
            piece = board.piece_at(square)
            row.append(
                {
                    "name": chess.square_name(square),
                    "symbol": piece.unicode_symbol() if piece else "",
                }
            )
        rows.append(row)
    return rows


@router.post("/games/{game_id}/move")
def make_move(game_id: str, move: str = Form(...)):
    """YOUR TASK.

    This endpoint receives a move as form data (field name "move", a UCI
    string like "e2e4") from the board page's fetch() call, applies it,
    and reports back what happened.

    Requirements:
    1. Look up the game via game_store.get_game(game_id). If it doesn't
       exist, raise HTTPException(404).
    2. Call chess_logic.attempt_move(board, move) to validate + apply it.
    3. If the move was rejected (result.ok is False), what HTTP status
       code fits an invalid request from the client? Raise an
       HTTPException with that status and the error message from the
       result.
    4. If it succeeded, return a JSON-serializable dict describing the
       new state — at minimum the board's FEN (board.fen()) so the
       frontend can re-render, plus whatever from MoveResult the UI
       should react to (check/checkmate/stalemate/whose turn it is).
       FastAPI will serialize a plain dict you return automatically.

    Think about: what should the client see if it POSTs an illegal move?
    A 200 with an "ok: false" body, or a 4xx status? (There's a real
    argument for the latter — an illegal move is a bad request, not a
    successful one that happened to fail.)
    """
    raise NotImplementedError("TODO: implement make_move")
