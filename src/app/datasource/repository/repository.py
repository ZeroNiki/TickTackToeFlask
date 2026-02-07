from threading import Lock
from uuid import UUID
from typing import Optional
from datasource.model.entity import Entity

class Repository:
    def __init__(self) -> None:
        self._storage: dict[UUID, Entity] = {}
        self._lock = Lock()

    def save(self, entity: Entity):
        with self._lock:
            self._storage[entity.id] = entity

    def get(self, game_id: UUID) -> Optional[Entity]:
        with self._lock:
            return self._storage.get(game_id)
