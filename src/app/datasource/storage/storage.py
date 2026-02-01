from threading import Lock
from typing import Dict
from datasource.model.game_entity import GameEntity

class GameStorage:
    def __init__(self) -> None:
        self._games: Dict[str, GameEntity] = {}
        self._lock = Lock()

    def save(self, game: GameEntity):
        with self._lock:
            self._games[game.id] = game

    def get(self, game_id: str) -> GameEntity | None:
        with self._lock:
            return self._games.get(game_id)
