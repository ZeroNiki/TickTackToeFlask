from typing import List

class Board:
    SIZE = 3

    def __init__(self, cells: List[List[int]]) -> None:
        self.cells = cells

    def is_empty(self, row: int, cel: int) -> bool:
        return self.cells[row][col] == 0 

    def make_move(self, row: int, col: int, player: int):
        if not self.is_empty(row, col):
            raise ValueError("Cage is occupied.")
        self.cells[row][col] = player

    def copy(self) -> "Board":
        return Board([row[:] for row in self.cells])
