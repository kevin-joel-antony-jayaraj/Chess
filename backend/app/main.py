from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from app.routes.game import router as game_router

app = FastAPI(title="Chess")

app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(game_router)


@app.get("/")
def root():
    return RedirectResponse(url="/games/new")
