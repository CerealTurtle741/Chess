# pip install chess
import chess
from chess import Move, Board, Outcome, Termination #this tracks moves made, wether they're legal and whose turn it is
board = chess.Board()

board.legal_moves  
#<LegalMoveGenerator at ... (Nh3, Nf3, Nc3, Na3, h3, g3, f3, e3, d3, c3, ...)>
chess.Move.from_uci("a8a1") in board.legal_moves
False

#board.push_san("h3")
#board.push_san("Nf6")
#board.push_san("h4")
#board.push_san("a6")
#board.push_san("h5")
#board.push_san("Nh5")# test here shows that taking pieces is functional (knight takes pawn on h5)
#board.push_san("Rh5")


if board.is_check(): #tracks if a player is in check or not
    print("Check")
if board.is_checkmate(): #tracks if a player is in checkmate or not
    print("Checkmate") 
board
Board('r1bqkb1r/pppp1Qpp/2n2n2/4p3/2B1P3/8/PPPP1PPP/RNB1K1NR b KQkq - 0 4')
print(board)
board.is_stalemate()
False
board.is_insufficient_material()
False
board.outcome()
#Outcome(termination=Termination.CHECKMATE:  1, winner=True)