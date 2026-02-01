from typing import List

class BoardEntity:
    def __init__(self, cells: List[List[int]]) -> None:
        self.cells = cells

    def copy(self) -> "BoardEntity":
        return BoardEntity([row[:] for row in self.cells])
