import pygame
from spritesheet import Spritesheet
import settings
from pathlib import Path
from abc import ABC, abstractmethod

base_dir = Path(__file__).resolve().parent
spritesheet_dir = base_dir / 'ChessPiecesArray.png'






class Piece(ABC):
    def __init__(
            self,
            spritesheet: str | Path,
            piece: str,
            color: str
            ) -> None:
        self.spritesheet_image = pygame.image.load(spritesheet).convert_alpha()
        self.piece_name = piece
        self.color = color
        self.sheet_index: tuple[int, int] = self.get_piece(color, piece)
        self.image = Spritesheet(self.spritesheet_image).get_image(60, 60, *self.sheet_index, 1)
        self.rect = self.image.get_rect()

    # a staticmethod is a method that doesnt operate on the instance of the class
    # is grouped with the class as it is only relevant as a function inside the class
    @staticmethod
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

    @abstractmethod
    def get_legal_moves():
        ...

class Pawn(Piece):
    def __init__(self, spritesheet: str | Path, color: str) -> None:
        super().__init__(spritesheet, 'pawn', color)

    def get_legal_moves(self):
        pass

class Rook(Piece):
    def __init__(self, spritesheet: str | Path, color: str) -> None:
        super().__init__(spritesheet, 'rook', color)
    
    def get_legal_moves(self):
        pass

class Bishop(Piece):
    def __init__(self, spritesheet: str | Path, color: str) -> None:
        super().__init__(spritesheet, 'bishop', color)
    
    def get_legal_moves(self):
        pass

class Knight(Piece):
    def __init__(self, spritesheet: str | Path, color: str) -> None:
        super().__init__(spritesheet, 'knight', color)
    
    def get_legal_moves(self):
        pass

class Queen(Piece):
    def __init__(self, spritesheet: str | Path, color: str) -> None:
        super().__init__(spritesheet, 'queen', color)
    
    def get_legal_moves(self):
        pass

class King(Piece):
    def __init__(self, spritesheet: str | Path, color: str) -> None:
        super().__init__(spritesheet, 'king', color)
    
    def get_legal_moves(self):
        pass

white_pawn = Pawn(spritesheet_dir, 'white')
white_rook = Rook(spritesheet_dir, 'white')
white_bishop = Bishop(spritesheet_dir, 'white')
white_knight = Knight(spritesheet_dir, 'white')
white_queen = Queen(spritesheet_dir, 'white')
white_king = King(spritesheet_dir, 'white')
black_pawn = Pawn(spritesheet_dir, 'black')
black_rook = Rook(spritesheet_dir, 'black')
black_bishop = Bishop(spritesheet_dir, 'black')
black_knight = Knight(spritesheet_dir, 'black')
black_queen = Queen(spritesheet_dir, 'black')
black_king = King(spritesheet_dir, 'black')
piece_list: dict[str, Piece] = {'a1':white_rook, 'b1':white_knight, 'c1':white_bishop, 'd1':white_queen, 'e1':white_king, 'f1':white_bishop, 'g1':white_knight, 'h1':white_rook,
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

