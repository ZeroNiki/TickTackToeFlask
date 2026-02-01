from domain.service.game_service import GameService
from domain.model.board import Board
from domain.model.game import Game
import math

class MinimaxSerivce(GameService):
    def get_next_move(self, game: Game, player: int) -> Board:
        best_score = -math.inf
        best_board = None

        for r in range(3):
            for c in range(3):
                if game.board.is_empty(r, c):
                    new_board = game.board.copy()
                    new_board.make_move(r, c, player)
                    score = self._minimax(new_board, False, player)
                    if score > best_score:
                        best_score = score
                        best_board = new_board

        return best_board

    def validate_board(self, prev: Board, current: Board) -> bool:
        changes = 0
        for r in range(3):
            for c in range(3):
                if prev.cells[r][c] != 0:
                    return false
                changes += 1
        return changes == 1

    def is_game_over(self, board: Board) -> bool:
        return self._winner(board) is not None or self._is_draw(board)

    def _minimax(self, board: Board, is_max: bool, player: int) -> int:
        winner = self._winner(board)
        if winner is not None:
            return winner * player
        if self._is_draw(board):
            return 0

        if is_max:
            best = -math.inf
            for r in range(3):
                for c in range(3):
                    if board.is_empty(r, c):
                        copy = board.copy()
                        copy.make_move(r, c, player)
                        best = max(best, self._minimax(copy, False, player))
            return best
        else:
            best = math.inf
            for r in range(3):
                for c in range(3):
                    if board.is_empty(r, c):
                        copy = board.copy()
                        copy.make_move(r, c, -player)
                        best = min(best, self._minimax(copy, True, player))
            return best

    def _winner(self, board: Board):
        lines = []

        lines.extend(board.cells)
        lines.extend(zip(*board.cells))
        lines.append([board.cells[i][i] for i in range(3)])
        lines.append([board.cells[i][2 - i] for i in range(3)])

        for line in lines:
            if sum(line) == 3:
                return 1
            if sum(line) == -3:
                return -1
        return None


    def _is_draw(self, board: Board) -> bool:
        return all(cell != 0 for row in board.cells for cell in row)
