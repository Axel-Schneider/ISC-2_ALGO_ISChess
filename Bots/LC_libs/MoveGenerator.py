from . import keys
from . import StringMethodes as sm

class MoveGenerator:
    def __init__(self):
        self._generators = {
            keys.PAWN: self.pawn_moves,
            keys.KNIGHT: self.knight_moves,
            keys.BISHOP: self.bishop_moves,
            keys.ROOK: self.rook_moves,
            keys.QUEEN: self.queen_moves,
            keys.KING: self.king_moves,
        }

    def get_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        return self._generators[board[col][row][0]](current_player, board, row, col)

    def pawn_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        direction: int = 0
        has_move: bool = True
        result = []
        if(sm.is_teammate(board[col][row], current_player)): 
            direction = 1
            has_move = row != 1
        else: 
            direction = -1
            has_move = row != 6

        next_row = row + direction
        if(not sm.is_occupated(board[col][next_row])):
            result.append((col, next_row))
            
            if(not has_move):
                second_row = next_row + direction
                if(not sm.is_occupated(board[col][second_row])):
                    result.append((col, second_row))

        right = row + 1
        left = row - 1
        if(sm.is_occupated(board[right][next_row]) and not sm.is_teammate(board[right][next_row])):
            result.append((right, second_row))
        if(sm.is_occupated(board[left][next_row]) and not sm.is_teammate(board[left][next_row])):
            result.append((left, second_row))



    def knight_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        pass

    def bishop_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        pass

    def rook_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        pass

    def queen_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        pass

    def king_moves(self, current_player, board, row: int, col: int) -> list[tuple[int, int]]:
        pass