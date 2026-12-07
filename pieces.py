import pygame
from spritesheet import Spritesheet
import settings
from pathlib import Path
from abc import ABC, abstractmethod
from dataclasses import dataclass
import chess
board = chess.Board().push_uci

base_dir = Path(__file__).resolve().parent
spritesheet_dir = base_dir / 'ChessPiecesArray.png'





@dataclass(init=False)
class Piece(ABC):
    def __init__(
            self,
            piece: str,
            color: str,
            square: str,
            ) -> None:
        self.spritesheet_image = pygame.image.load(spritesheet_dir).convert_alpha()
        self.piece_name = piece
        self.color = color
        self.sheet_index: tuple[int, int] = self.get_piece(color, piece)
        self.image = Spritesheet(self.spritesheet_image).get_image(60, 60, *self.sheet_index, 1)
        self.rect = self.image.get_rect()
        self.starting_square = square
        self.square = square

    # a staticmethod is a method that doesnt operate on the instance of the class so no self insatnce is passed in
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
        return (piece_index, color_index)

    @abstractmethod
    def get_legal_moves():
        ...

class Pawn(Piece):
    def __init__(self, color: str, square: str) -> None:
        super().__init__('pawn', color, square)

    def get_legal_moves(self):
        pass

class Rook(Piece):
    def __init__(self, color: str, square: str) -> None:
        super().__init__('rook', color, square)
    
    def get_legal_moves(self):
        pass

class Bishop(Piece):
    def __init__(self, color: str, square: str) -> None:
        super().__init__('bishop', color, square)
    
    def get_legal_moves(self):
        pass

class Knight(Piece):
    def __init__(self, color: str, square: str) -> None:
        super().__init__('knight', color, square)
    
    def get_legal_moves(self):
        pass

class Queen(Piece):
    def __init__(self, color: str, square: str) -> None:
        super().__init__('queen', color, square)
    
    def get_legal_moves(self):
        pass

class King(Piece):
    def __init__(self, color: str, square: str) -> None:
        super().__init__('king', color, square)
    
    def get_legal_moves(self):
        pass


piece_list: list[Piece] = [
    Rook('white', 'a1'), Knight('white', 'b1'), Bishop('white', 'c1'), Queen('white', 'd1'), King('white', 'e1'), Bishop('white', 'f1'), Knight('white', 'g1'), Rook('white', 'h1'),
    Pawn('white', 'a2'), Pawn('white', 'b2'), Pawn('white', 'c2'), Pawn('white', 'd2'), Pawn('white', 'e2'), Pawn('white', 'f2'), Pawn('white', 'g2'), Pawn('white', 'h2'),
    Rook('black', 'a8'), Knight('black', 'b8'), Bishop('black', 'c8'), Queen('black', 'd8'), King('black', 'e8'), Bishop('black', 'f8'), Knight('black', 'g8'), Rook('black', 'h8'),
    Pawn('black', 'a7'), Pawn('black', 'b7'), Pawn('black', 'c7'), Pawn('black', 'd7'), Pawn('black', 'e7'), Pawn('black', 'f7'), Pawn('black', 'g7'), Pawn('black', 'h7'),
    ]

class PieceException(Exception):
    """An exception for pieces"""
class PieceNameException(PieceException):
    """If the piece's name is not in the index for the pieces"""
class PieceColorException(PieceException):
    """If the piece's color is not right"""

