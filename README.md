# Chess

A chess website, built in phases to learn FastAPI, React, ORMs, PostgreSQL,
and Firebase Auth.

## Phase 1 — FastAPI + python-chess, server-rendered board

Two `TODO` spots are left for you to implement — see:
- `backend/app/chess_logic.py` — `attempt_move()`
- `backend/app/routes/game.py` — `make_move()`

### Run it

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --app-dir .
```

Visit http://127.0.0.1:8000 — it redirects to a new game. Two browser tabs
on the same game URL let you play both sides for now (no auth yet).
