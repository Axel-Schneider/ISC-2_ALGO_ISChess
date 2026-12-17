from . import keys
from . import StringMethodes as sm

class MoveGenerator:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False

        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._generators = {
            keys.PAWN: self.pawn_moves,
            keys.KNIGHT: self.knight_moves,
            keys.BISHOP: self.bishop_moves,
            keys.ROOK: self.rook_moves,
            keys.QUEEN: self.queen_moves,
            keys.KING: self.king_moves,
        }

    def get_board_moves(self, current_player, board) -> dict[tuple[int, int], list[tuple[int, int]]]:
        # Callers provide the player's color ("w" or "b"), not a piece
        # value such as "pw".  Extracting a team from it would skip the
        # first character and fail for a one-character color.
        team = current_player
        result = {}
        
        for i, row in enumerate(board):
            for j, cas in enumerate(row):
                if cas != "" and sm.is_teammate(cas, team):
                    result[(i, j)] = self.get_moves(current_player, board, j, i)

        return result

    def get_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        return self._generators[board[col][row][0]](current_player, board, row, col)

    def pawn_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        direction = 1 if current_player == keys.WHITE else -1
        start_row = 1 if direction == 1 else 6
        result = []

        next_row = row + direction
        if 0 <= next_row < 8 and not sm.is_occupated(board[col][next_row]):
            result.append((col, next_row))
            second_row = row + 2 * direction
            if row == start_row and not sm.is_occupated(board[col][second_row]):
                result.append((col, second_row))

        for target_col in (col - 1, col + 1):
            if 0 <= target_col < 8 and 0 <= next_row < 8:
                target = board[target_col][next_row]
                if sm.is_occupated(target) and not sm.is_teammate(target, current_player):
                    result.append((target_col, next_row))
        return result

    def knight_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        result = []
        for dc, dr in ((1, 2), (2, 1), (2, -1), (1, -2),
                       (-1, -2), (-2, -1), (-2, 1), (-1, 2)):
            target_col, target_row = col + dc, row + dr
            if 0 <= target_col < 8 and 0 <= target_row < 8:
                target = board[target_col][target_row]
                if not sm.is_occupated(target) or not sm.is_teammate(target, current_player):
                    result.append((target_col, target_row))
        return result

    def bishop_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        return self._sliding_moves(current_player, board, row, col,
                                   ((1, 1), (1, -1), (-1, 1), (-1, -1)))

    def rook_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        return self._sliding_moves(current_player, board, row, col,
                                   ((1, 0), (-1, 0), (0, 1), (0, -1)))

    def queen_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        return self._sliding_moves(current_player, board, row, col,
                                   ((1, 1), (1, -1), (-1, 1), (-1, -1),
                                    (1, 0), (-1, 0), (0, 1), (0, -1)))

    def king_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        result = []
        for dc in (-1, 0, 1):
            for dr in (-1, 0, 1):
                if dc == 0 and dr == 0:
                    continue
                target_col, target_row = col + dc, row + dr
                if 0 <= target_col < 8 and 0 <= target_row < 8:
                    target = board[target_col][target_row]
                    if not sm.is_occupated(target) or not sm.is_teammate(target, current_player):
                        result.append((target_col, target_row))
        return result

    def _sliding_moves(self, current_player, board, row, col, directions):
        result = []
        for dc, dr in directions:
            target_col, target_row = col + dc, row + dr
            while 0 <= target_col < 8 and 0 <= target_row < 8:
                target = board[target_col][target_row]
                if not sm.is_occupated(target):
                    result.append((target_col, target_row))
                else:
                    if not sm.is_teammate(target, current_player):
                        result.append((target_col, target_row))
                    break
                target_col += dc
                target_row += dr
        return result
