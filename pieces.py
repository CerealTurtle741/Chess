import pygame
from spritesheet import Spritesheet
import settings
from pathlib import Path

base_dir = Path(__file__).resolve().parent
spritesheet_dir = base_dir / 'ChessPiecesArray.png'



def get_piece(color: str, piece_name: str) -> tuple[int, int]:
    piece_index: int | None = None
    color_index: int | None = None
    for i, piece in enumerate(settings.PIECES):
        if piece == piece_name:
            piece_index = i
    if piece_index is None:
        raise PieceNameException(f'Piece: {piece_name} is not a valid piece')
    if color == 'white':
        color_index = 1
    elif color == 'black':
        color_index = 0
    else:
        raise PieceColorException(f'Color: {color} is not valid for the game\nAccepted Colors: ["black", "white"]')
    print(piece_index, color_index)
    return (piece_index, color_index)


class Piece(pygame.sprite.Sprite):
    def __init__(
            self,
            spritesheet: str | Path,
            piece: str,
            color: str
            ) -> None:
        super().__init__()
        self.spritesheet_image = pygame.image.load(spritesheet).convert_alpha()
        self.piece_name = piece
        self.color = color
        self.sheet_index: tuple[int, int] = get_piece(color, piece)
        self.image = Spritesheet(self.spritesheet_image).get_image(60, 60, *self.sheet_index, 1)
        self.rect = self.image.get_rect()

white_pawn = Piece(spritesheet_dir, 'pawn', 'white')
white_rook = Piece(spritesheet_dir, 'rook', 'white')
white_bishop = Piece(spritesheet_dir, 'bishop', 'white')
white_knight = Piece(spritesheet_dir, 'knight', 'white')
white_queen = Piece(spritesheet_dir, 'queen', 'white')
white_king = Piece(spritesheet_dir, 'king', 'white')
black_pawn = Piece(spritesheet_dir, 'pawn', 'black')
black_rook = Piece(spritesheet_dir, 'rook', 'black')
black_bishop = Piece(spritesheet_dir, 'bishop', 'black')
black_knight = Piece(spritesheet_dir, 'knight', 'black')
black_queen = Piece(spritesheet_dir, 'queen', 'black')
black_king = Piece(spritesheet_dir, 'king', 'black')
piece_list = {'a1':white_rook, 'b1':white_knight, 'c1':white_bishop, 'd1':white_queen, 'e1':white_king, 'f1':white_bishop, 'g1':white_knight, 'h1':white_rook,
              'a2':white_pawn,'b2':white_pawn,'c2':white_pawn,'d2':white_pawn,'e2':white_pawn,'f2':white_pawn,'g2':white_pawn,'h2':white_pawn,
              'a7':black_pawn,'b7':black_pawn,'c7':black_pawn,'d7':black_pawn,'e7':black_pawn,'f7':black_pawn,'g7':black_pawn,'h7':black_pawn,
              'a8':black_rook, 'b8':black_knight, 'c8':black_bishop, 'd8':black_queen, 'e8':black_king, 'f8':black_bishop, 'g8':black_knight, 'h8':black_rook,
              }


class PieceException(Exception):
    """An exception for pieces"""
class PieceNameException(PieceException):
    """If the piece's name is not in the index for the pieces"""
class PieceColorException(PieceException):
    """If the piece's color is not right"""

