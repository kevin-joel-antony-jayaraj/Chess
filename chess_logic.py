import chess

from chess import Move
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

class moveRequest(BaseModel):
    move: str

app = FastAPI()
board = chess.Board()

#boilerplate right here for CORS, becuase brower blocks calls between
#fornt and and backend I think

#it's a securit feature, where the front end and the backend 
# must be part of the same port 
# so you dont get hacked out of your splendourous net worth 

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)



@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

@app.post("/move")
def send_move(request: moveRequest):

    try: 
        board.push_san(request.move)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid move")
    
    if board.is_checkmate():
        return {"status": "checkmate", "board": str(board), "turn": "None"}

    if board.turn == chess.WHITE:
        if board.is_check():
            return {"status": "check", "board": str(board), "turn": "White"}
        return {"status": "valid_move", "board": str(board), "turn": "White"}
    else:
        if board.is_check():
            return {"status": "check", "board": str(board), "turn": "Black"}
        return {"status": "valid_move", "board": str(board), "turn": "Black"}


    # wait I need to function to check if this move is legit
    # chekd against the current baord state 
    # if the move is valid, then get the updated baord and send it on 
    #to the frontend 

@app.post("/reset")
def reset_board():
    board.reset()
    return {"status": "board_reset", "board": str(board), "turn": "White"}


def print_board(board): #this gets the original board, checks it with the current baord, updates and then prints it
    fen_string = board.fen()
    board = chess.Board(fen_string)
    print(board)

def update_board(board):
    board_state = board.piece_map()
    board_dictionary = {}
    for square_index, piece in board_state.items():
        coordinate_string = chess.square_name(square_index)
        board_dictionary[coordinate_string] = piece.symbol()
    return board_dictionary


update_board(board)





