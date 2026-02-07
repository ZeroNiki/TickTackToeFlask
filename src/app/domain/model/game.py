from uuid import UUID, uuid4
from .board import GameBoard

class Game:
    def __init__(self, game_id: UUID = None, board: GameBoard = None) -> None:
        self.id = game_id or uuid4()
        self.board = board or GameBoard()
        self.current_player = 1
