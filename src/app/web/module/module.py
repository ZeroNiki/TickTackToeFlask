from datasource.repository.repository import Repository
from domain.service.minimax import MiniMax

repo = Repository()
game_service = MiniMax(repo)
