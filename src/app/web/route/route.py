from uuid import UUID
from flask import Blueprint, jsonify, request

from domain.model.game import Game
from web.mapper.mapper import WebMapper
from web.module.module import repo, service

bp = Blueprint("game", __name__)

def board_to_ascii(board):
    symbol = {0: " ", 1: "X", 2: "O"}
    return [[symbol[c] for c in row] for row in board]

@bp.route("/game", methods=["POST"])
def create_game():
    """
    Create new game
    ---
    responses:
      201:
        description: Game created
        schema:
          type: object
          properties:
            game_id:
              type: string
            board:
              type: array
              items:
                type: array
                items:
                  type: integer
    """
    game = Game()
    repo.save(game)
    dto = WebMapper.domain_to_dto(game)
    dto_dict = dto.to_json()
    dto_dict["board_ascii"] = board_to_ascii(game.board.board)
    return jsonify(dto.to_json()), 201

@bp.route("/game/<uuid:game_id>", methods=["GET"])
def get_game(game_id: UUID):
    """
    Get game state
    ---
    parameters:
      - name: game_id
        in: path
        type: string
        required: true
        description: Game UUID
    responses:
      200:
        description: Game state
        schema:
          type: object
          properties:
            game_id:
              type: string
            board:
              type: array
              items:
                type: array
                items:
                  type: integer 
            board_ascii:
              type: string
      404:
        description: Game not found
    """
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
    """
    Player move
    ---
    parameters:
      - name: game_id
        in: path
        type: string
        required: true
      - name: body
        in: body
        schema:
          type: object
          required:
            - board 
          properties:
              board:
                  type: array
                  items:
                    type: array
                    items:
                      type: integer 
    responses:
      200:
        description: Updated game
      400:
        description: Invalid move
      404:
        description: Game not found
    """
    data = request.get_json()

    if not data or "board" not in data:
        return jsonify({"error": "Board missing"}), 400

    player_char = data["player"].upper()
    if player_char not in ["X", "O"]:
        return jsonify({"error": "Invalid player"}), 400
    player = 1 if player_char == "X" else 2

    entity = repo.get(game_id)
    if not entity:
        return jsonify({"error": "Game not found"}), 404

    domain_game = WebMapper.dto_to_domain(WebMapper.domain_to_dto(entity))

    
    from domain.model.board import GameBoard
    player_board = GameBoard(data["board"])

    if not player_board.validate_board(domain_game.board, player):
        return jsonify({"error": "Board tampering detected"}), 400

    domain_game.board = player_board

    if player == 1:
        service.get_next_move(domain_game, player=2)
    elif player == 2:
        service.get_next_move(domain_game, player=1)

    repo.save(WebMapper.domain_to_dto(domain_game))
    dto = WebMapper.domain_to_dto(domain_game)
    dto_dict = dto.to_json()
    dto_dict["board_ascii"] = board_to_ascii(domain_game.board.board)

    return jsonify(dto_dict)

@bp.route("/game/<uuid:game_id>/status", methods=["GET"])
def status(game_id: UUID):
    """
    Game status
    ---
    parameters:
      - name: game_id
        in: path
        type: string
        required: true
    responses:
      200:
        description: Game status
        schema:
          type: object
          properties:
            winner:
              type: integer
            over:
              type: boolean
    """
    entity = repo.get(game_id)
    if not entity:
        return jsonify({"error": "Game not found"}), 404
    game = WebMapper.dto_to_domain(WebMapper.domain_to_dto(entity))
    status = service.check_game_over(game)
    return jsonify(status)
