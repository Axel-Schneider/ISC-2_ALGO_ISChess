# from Bots.ChessBotList import register_chess_bot
# import random

# #   Simply move the pawns forward and tries to capture as soon as possible
# def random_mover(player_sequence, board, time_budget, **kwargs):
#     color = player_sequence[1]
#     print(color)
#     pieces = []
#     for i in range(0, len(board)):
#         for j in range(0, len(board[0])):
#             if(board[i][j] == "p" + color): 
#                 pieces.append((i, j))
#     print(pieces)
#     rdm_pc = pieces[int(random.random()*len(pieces))]
#     mv = (rdm_pc[0] + 1, rdm_pc[1])
#     return rdm_pc, mv
    

# #   Example how to register the function
# register_chess_bot("Random mover", random_mover)
