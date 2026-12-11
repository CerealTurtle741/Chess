from pathlib import Path


type piece_list = list[str]
PIECES: piece_list = ['queen', 'king', 'rook', 'knight', 'bishop', 'pawn']

PIECE_SIZE = 60

base_dir = Path(__file__).resolve().parent
spritesheet_dir = base_dir / 'ChessPiecesArray.png'