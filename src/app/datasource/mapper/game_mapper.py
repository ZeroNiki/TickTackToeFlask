from domain.model.board import Board as DomainBaord
from domain.model.game import Game as DomainGame
from datasource.model.board_entity import BoardEntity
from datasource.model.game_entity import GameEntity 

class GameMapper:
    @staticmethod
    def to_entity(domain_game: DomainGame) -> GameEntity:
        board_entity = BoardEntity([row[:] for row in domain_game.board.cells])
        return GameEntity(board_entity, domain_game.id)

    @staticmethod
    def to_domain(entity: GameEntity) -> DomainGame:
        domain_board = DomainBaord([row[:] for row in entity.board.cells])
        return DomainGame(domain_board, entity.id)
