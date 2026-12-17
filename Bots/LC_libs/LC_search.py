from .LC_evaluation import evaluate
from .MoveGenerator import MoveGenerator
from Bots.LC_libs.MovePiece import move_piece
from .keys import WHITE, BLACK

mg = MoveGenerator()
DEPTH = 2

def search(board, player_sequence, time_budget):
    team = player_sequence[1]
    color = 1 if team == WHITE else -1

    # The arena gives each player a board with their pawns moving down.
    # Search in the generator's frame, with white pawns moving down.
    if team == BLACK:
        board = [row[::-1] for row in reversed(board)]

    moves = mg.get_board_moves(team, board)

    bestMove = None
    bestEvaluation = float("-inf")

    for key, pc_moves in moves.items():
        for mv in pc_moves:
            value = -negamax(move_piece(board, key, mv), DEPTH - 1, float("-inf"), float("inf"), -color)
            if(value > bestEvaluation):
                bestMove = (key, mv)
                bestEvaluation = value
    if team == BLACK and bestMove is not None:
        height, width = len(board), len(board[0])
        start, end = bestMove
        return (
            (height - 1 - start[0], width - 1 - start[1]),
            (height - 1 - end[0], width - 1 - end[1]),
        )
    return bestMove


def negamax(board, depth, a, b, color):
    team = WHITE if color == 1 else BLACK
    moves = mg.get_board_moves(team, board)
    if depth == 0:
        en_moves = mg.get_board_moves(WHITE if(team == BLACK) else BLACK, board)
        return evaluate(board, team, moves, en_moves)

    if not moves:
        en_moves = mg.get_board_moves(WHITE if(team == BLACK) else BLACK, board)
        return evaluate(board, team, moves, en_moves)
    
    value = float("-inf")

    for key, pc_moves in moves.items():
        for mv in pc_moves:
            value = max(value, -negamax(move_piece(board, key, mv), depth-1, -b, -a, -color))
            a = max(a, value)
            if(a >= b):
                return value

    return value
