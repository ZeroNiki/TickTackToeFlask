from uuid import UUID
from flask import Blueprint, jsonify, request

from domain.model.game import Game
from web.module.module import game_service
from web.mapper.mapper import WebMapper
from datasource.repository.repository import Repository

bp = Blueprint("game", __name__)
repo = Repository()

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

    game = repo.get(game_id)
    if not game:
        return jsonify({"error": "Game not found"}), 404

    from domain.model.board import GameBoard
    player_board = GameBoard(data["board"])

    if not player_board.validate_board(game.board, player=1):
        return jsonify({"error": "Board tampering detected"}), 400

    if game.board.check_game_over()["over"]:
        return jsonify({"error": "Game already finished"}), 400

    game.board = player_board

    game_service.get_next_move(game, player=2)

    repo.save(game)

    dto = WebMapper.domain_to_dto(game)
    return jsonify(dto.to_json())
