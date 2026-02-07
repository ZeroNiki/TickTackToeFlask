from uuid import UUID
from typing import List

class Entity:
    def __init__(self, game_id: UUID, board: List[List[int]]) -> None:
        self.id = game_id
        self.board = board
