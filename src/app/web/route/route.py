from uuid import UUID
from flask import Blueprint, jsonify, request

from di.container import Container
from domain.model.game import Game
from web.module.module import game_service
from web.mapper.mapper import WebMapper
from datasource.repository.repository import Repository

bp = Blueprint("game", __name__)
service = Container.get_service()
repo = Container.get_repository() 

@bp.route("/game", methods=["POST"])
def create_game():
    game = Game()
    repo.save(game)

    dto = WebMapper.domain_to_dto(game)
    return jsonify(dto.to_json()), 201

@bp.route("/game/<uuid:game_id>", methods=["POST"])
def update_game(game_id: UUID):
    data = request.get_json()

    if not data or "board" not in data:
        return jsonify({"error": "Board missing"}), 400

    entity = repo.get(game_id)
    if not entity:
        return jsonify({"error": "Game not found"}), 404

    domain_game = WebMapper.dto_to_domain(WebMapper.domain_to_dto(entity))

    from domain.model.board import GameBoard
    player_board = GameBoard(data["board"])
    if not player_board.validate_board(domain_game.board, player=1):
        return jsonify({"error": "Board tampering detected"}), 400

    domain_game.board = player_board

    service.get_next_move(domain_game, player=2)

    repo.save(WebMapper.domain_to_dto(domain_game))

    return jsonify(WebMapper.domain_to_dto(domain_game).to_json())
