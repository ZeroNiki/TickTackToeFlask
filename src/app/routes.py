from flask import Blueprint, jsonify, request
from domain.model.game import Game
from domain.service.minimax import MiniMax

bp = Blueprint("game", __name__)
service = MiniMax()
game = Game()

@bp.route("/move/<int:player>", methods=["POST"])
def move(player):
    data = service.get_next_move(game, player)
    return jsonify(data)

@bp.route("/status")
def status():
    return jsonify(service.check_game_over(game))
