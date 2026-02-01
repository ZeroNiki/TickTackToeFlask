from domain.model.game import Game as DomainGame
from datasource.storage.storage import GameStorage
from datasource.mapper.game_mapper import GameMapper

class GameRepo:
    def __init__(self, storage: GameStorage):
        self._storage = storage

    def save_game(self, game: DomainGame):
        entity = GameMapper.to_entity(game)
        self._storage.save(entity)

    def get_game(self, game_id: str) -> DomainGame | None:
        entity = self._storage.get(game_id)
        if entity:
            return GameMapper.to_domain(entity)

        return None
