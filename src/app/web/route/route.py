from uuid import UUID
from flask import Blueprint, jsonify

from domain.model.game import Game
from domain.service.minimax import MiniMax
from datasource.repository.repository import Repository

bp = Blueprint("game", __name__)
repo = Repository()
service = MiniMax(repo)

games: dict[UUID, Game] = {}

@bp.route("/games", methods=["POST"])
def create_game():
    game = Game()
    games[game.id] = game

    return jsonify({"game_id": str(game.id), "board": game.board.board})

@bp.route("/games/<uuid:game_id>/move/<int:player>", methods=["POST"])
def move(game_id: UUID, player: int):
    game = games.get(game_id)
    if not game:
        return jsonify({"error": "Game not found"}), 404

    data = service.get_next_move(game, player)

    return jsonify(data)

@bp.route("/games/<uuid:game_id>/status")
def status(game_id: UUID):
    game = games.get(game_id)
    if not game:
        return jsonify({"error": "Game not found"}), 404

    return jsonify(service.check_game_over(game))
