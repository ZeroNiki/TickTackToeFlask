from uuid import UUID
from web.model.board import BoardWeb

class GameWeb:
    def __init__(self, game_id: UUID, board: BoardWeb) -> None:
        self.id = game_id
        self.board = board

    @staticmethod
    def from_json(game_id: UUID, data: dict) -> "GameWeb":
        return GameWeb(game_id, BoardWeb.from_json(data))

    def to_json(self):
        return {"game_id": str(self.id), **self.board.to_json()}
