import copy
from typing import List, Optional, Tuple

class GameBoard:
    def __init__(self, board: Optional[List[List[int]]] = None) -> None:
        self.board: List[List[int]] = board if board else [[0] * 3 for _ in range(3)]

    def copy(self) -> 'GameBoard':
        return GameBoard(copy.deepcopy(self.board))

    def get_possible_moves(self) -> List[Tuple[int, int]]:
        return [(i, j) for i in range(3) for j in range(3) if self.board[i][j] == 0]

    def check_game_over(self):
        board = self.board

        for i in range(3):
            if board[i][0] != 0 and all(board[i][j] == board[i][0] for j in range(3)):
                return {"winner": board[i][0], "over": True}
            if board[0][i] != 0 and all(board[j][i] == board[0][i] for j in range(3)):
                return {"winner": board[0][i], "over": True}

        if board[0][0] != 0 and all(board[i][i] == board[0][0] for i in range(3)):
            return {"winner": board[0][0], "over": True}
        if board[0][2] != 0 and all(board[i][2-i] == board[0][2] for i in range(3)):
            return {"winner": board[0][2], "over": True}

        if all(board[i][j] != 0 for i in range(3) for j in range(3)):
            return {"winner": 0, "over": True}

        return {"winner": None, "over": False}

    def validate_board(self, prev: 'GameBoard', player: int) -> bool:
        diff = 0

        for i in range(3):
            for j in range(3):
                old = prev.board[i][j]
                new = self.board[i][j]

                if old != 0 and old != new:
                    return False

                if old == 0 and new == player:
                    diff += 1

        return diff == 1
