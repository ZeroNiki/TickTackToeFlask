from abc import ABC, abstractmethod
from domain.model.game import Game
from domain.model.board import GameBoard

class GameService(ABC):
    @abstractmethod
    def get_next_move(self, game: Game, player: int):
        pass

    @abstractmethod
    def validate_board(self, current: GameBoard, prev: GameBoard) -> bool:
        pass

    @abstractmethod
    def check_game_over(self, game: Game):
        pass
