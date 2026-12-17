from . import keys

def is_occupated(str) -> bool:
    return str != ""

def get_team(player_sequance) -> str:
    return player_sequance[1]

def is_teammate(str, team) -> bool:
    return str[1] == team

def is_white(str) -> bool:
    return str[1] == keys.WHITE

def is_black(str) -> bool:
    return str[1] == keys.BLACK


def is_pawn(str) -> bool:
    return str[0] == keys.PAWN

def is_knight(str) -> bool:
    return str[0] == keys.KNIGHT

def is_bishop(str) -> bool:
    return str[0] == keys.BISHOP

def is_rook(str) -> bool:
    return str[0] == keys.ROOK

def is_queen(str) -> bool:
    return str[0] == keys.QUEEN

def is_king(str) -> bool:
    return str[0] == keys.KING
