from typing import List

class BoardWeb:
    def __init__(self, board: List[List[int]]) -> None:
        self.board = board

    @staticmethod
    def from_json(data: dict) -> "BoardWeb":
        return BoardWeb(board=data["board"])

    def to_json(self):
        return {"board": self.board}
