from domain.service.minimax import MiniMax
from datasource.repository.repository import Repository

class Container:
    _repo_instance: Repository | None = None

    @classmethod
    def get_repository(cls) -> Repository:
        if cls._repo_instance is None:
            cls._repo_instance = Repository()
        return cls._repo_instance

    @classmethod
    def get_service(cls) -> MiniMax:
        repo = cls.get_repository()
        return MiniMax(repo)
