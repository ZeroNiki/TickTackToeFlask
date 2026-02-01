from abc import ABC, abstractmethod
from domain.model.game import Game
from domain.model.board import Board

class GameService(ABC):
    @abstractmethod
    def get_next_move(self, game: Game, player: int) -> Board:
        pass

    @abstractmethod
    def validate_board(self, prev: Board, current: Board) -> bool:
        pass

    @abstractmethod
    def is_game_over(self, board: Board) -> bool:
        pass
