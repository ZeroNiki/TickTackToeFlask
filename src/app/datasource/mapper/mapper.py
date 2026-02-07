from domain.model.game import Game
from datasource.model.entity import Entity

class Mapper:
    @staticmethod
    def to_entity(game: Game) -> Entity:
        return Entity(game.id, game.board.board)

    @staticmethod
    def to_domain(entity: Entity) -> Game:
        from domain.model.board import GameBoard
        board = GameBoard(entity.board)
        return Game(entity.id, board)
