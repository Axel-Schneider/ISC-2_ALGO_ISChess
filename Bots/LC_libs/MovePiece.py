def move_piece(board, start, dest):
    new_board = [row.copy() for row in board]
    new_board[dest[0]][dest[1]] = board[start[0]][start[1]]
    new_board[start[0]][start[1]] = ""
    return new_board