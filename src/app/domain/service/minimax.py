from domain.service.game_service import GameService
from domain.model.game import Game
from domain.model.board import GameBoard

class MiniMax(GameService):
    def minimax(self, board: GameBoard, player: int, current_player: int):
        result = board.check_game_over()
        if result["over"]:
            if result["winner"] == current_player:
                return 1
            elif result["winner"] == 0:
                return 0
            else:
                return -1

        moves = board.get_possible_moves()
        if player == current_player:
            best_score = -999
            for move in moves:
                i, j = move
                board.board[i][j] = player
                score = self.minimax(board, 3 - player, current_player)
                board.board[i][j] = 0
                best_score = max(score, best_score)
            return best_score
        else:
            best_score = 999 
            for move in moves:
                i, j = move
                board.board[i][j] = player
                score = self.minimax(board, 3 - player, current_player)
                board.board[i][j] = 0
                best_score = min(score, best_score)
            return best_score

    def get_next_move(self, game: Game, player: int):
        board = game.board
        best_score = -999
        best_move = None

        for i, j in board.get_possible_moves():
            board.board[i][j] = player
            score = self.minimax(board, 3 - player, player)
            board.board[i][j] = 0
            if score > best_score:
                best_score = score
                best_move = (i, j)


        if best_move:
            board.board[best_move[0]][best_move[1]] = player

        return {"row": best_move[0], "col": best_move[1], "board": board.board}


    def validate_board(self, current: GameBoard, prev: GameBoard) -> bool:
        return current.validate_board(prev)

    def check_game_over(self, game: Game):
        return game.board.check_game_over()
