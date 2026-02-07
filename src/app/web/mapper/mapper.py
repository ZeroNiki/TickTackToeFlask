from domain.model.game import Game
from domain.model.board import GameBoard
from web.model.game import GameWeb
from web.model.board import BoardWeb

class WebMapper:
    @staticmethod
    def domain_to_dto(game: Game) -> GameWeb:
        return GameWeb(game.id, BoardWeb(game.board.board))

    @staticmethod
    def dto_to_domain(dto: GameWeb) -> Game:
        board = GameBoard(dto.board.board)
        game = Game(dto.id)
        game.board = board
        return game 
