from domain.service.game_service import GameService
from domain.model.game import Game
from domain.model.board import Board
from datasource.repository.game_repo import GameRepo

class RepoService(GameService):
    def __init__(self, repository: GameRepo):
        self._repo = repository

    def get_next_move(self, game: Game, player: int) -> Board:
        return game.board

    def validate_board(self, prev: Board, current: Board) -> bool:
        changes = 0
        for r in range(3):
            for c in range(3):
                if prev.cells[r][c] != current.cells[r][c]:
                    if prev.cells[r][c] != 0:
                        return False
                    changes += 1
        return changes == 1

    def is_game_over(self, board: Board) -> bool:
        for i in range(3):
            if abs(sum(board.cells[i])) == 3:
                return True
            if abs(sum(board.cells[j][i] for j in range(3))) == 3:
                return True

        if abs(sum(board.cells[i][i] for i in range(3))) == 3:
            return True
        if abs(sum(board.cells[i][2 - i] for i in range(3))) == 3:
            return True
        if all(cell != 0 for row in board.cells for cell in row):
            return True

        return False
