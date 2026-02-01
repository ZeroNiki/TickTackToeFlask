from uuid import uuid4
from domain.model.board import Board

class GameEntity:
    def __init__(self, board: Board, game_id: str | None = None) -> None:
        self.id = game_id or str(uuid4())
        self.board = board
