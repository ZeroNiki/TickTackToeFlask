from uuid import UUID
from flask import Blueprint, jsonify, request

from di.container import Container
from domain.model.game import Game
from web.mapper.mapper import WebMapper

bp = Blueprint("game", __name__)
service = Container.get_service()
repo = Container.get_repository() 

def board_to_ascii(board):
    symbol = {0: " ", 1: "X", 2: "O"}
    rows = [" | ".join(f"{symbol[cell]:^3}" for cell in row) for row in board]
    return "\n-----------\n".join(rows)

@bp.route("/game", methods=["POST"])
def create_game():
    game = Game()
    repo.save(game)
    dto = WebMapper.domain_to_dto(game)
    dto_dict = dto.to_json()
    dto_dict["board_ascii"] = board_to_ascii(game.board.board)
    return jsonify(dto.to_json()), 201

@bp.route("/game/<uuid:game_id>", methods=["GET"])
def get_game(game_id: UUID):
    entity = repo.get(game_id)
    if not entity:
        return jsonify({"error": "Game not found"}), 404
    game = WebMapper.dto_to_domain(WebMapper.domain_to_dto(entity))
    dto = WebMapper.domain_to_dto(game)
    dto_dict = dto.to_json()
    dto_dict["board_ascii"] = board_to_ascii(game.board.board)
    return jsonify(dto_dict)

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
    dto = WebMapper.domain_to_dto(domain_game)
    dto_dict = dto.to_json()
    dto_dict["board_ascii"] = board_to_ascii(domain_game.board.board)

    return jsonify(dto_dict)

@bp.route("/game/<uuid:game_id>/status", methods=["GET"])
def status(game_id: UUID):
    entity = repo.get(game_id)
    if not entity:
        return jsonify({"error": "Game not found"}), 404
    game = WebMapper.dto_to_domain(WebMapper.domain_to_dto(entity))
    status = service.check_game_over(game)
    return jsonify(status)
