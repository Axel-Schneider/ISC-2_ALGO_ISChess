from .LC_evaluation import evaluate
from .MoveGenerator import MoveGenerator
from Bots.LC_libs.MovePiece import move_piece
from .keys import WHITE, BLACK

mg = MoveGenerator()
DEPTH = 3

def search(board, player_sequence, time_budget):
    team = player_sequence[1]
    color = 1 if team == WHITE else -1

    moves = mg.get_board_moves(team, board)

    bestMove = None
    bestEvaluation = float("-inf")

    for key, pc_moves in moves.items():
        for mv in pc_moves:
            value = -negamax(move_piece(board, key, mv), DEPTH - 1, -color)
            if(value > bestEvaluation):
                bestMove = (key, mv)
                bestEvaluation = value
    return bestMove


def negamax(board, depth, color):
    team = WHITE if color == 1 else BLACK
    if(depth == 0): return evaluate(board, team)

    moves = mg.get_board_moves(team, board)

    if not moves:
        return evaluate(board, team)
    
    value = float("-inf")

    for key, pc_moves in moves.items():
        for mv in pc_moves:
            value = max(value, -negamax(move_piece(board, key, mv), depth-1, -color))

    return value
