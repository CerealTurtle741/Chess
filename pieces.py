import pygame
from spritesheet import Spritesheet
from settings import PIECES, spritesheet_dir
import chess
board = chess.Board().push_uci







class Piece:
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
        self.rect: pygame.Rect = self.image.get_rect()
        self.starting_square = square
        self.square = square

    # a staticmethod is a method that doesnt operate on the instance of the class so no self insatnce is passed in
    # is grouped with the class as it is only relevant as a function inside the class
    @staticmethod
    def get_piece(color: str, piece_name: str) -> tuple[int, int]:
        piece_index: int | None = None
        color_index: int | None = None
        for i, piece in enumerate(PIECES):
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

    def promote(self, piece_type: str) ->None:
        piece_name = {'q': 'queen', 'n': 'knight', 'b': 'bishop', 'r': 'rook'}
        if piece_type not in piece_name.keys():
            return
        self.piece_name = piece_name[piece_type]
        self.sheet_index = self.get_piece(self.color, self.piece_name)
        self.image = Spritesheet(self.spritesheet_image).get_image(60, 60, *self.sheet_index, 1)
        self.rect = self.image.get_rect()
        print(self.piece_name)



# hardcoded default piece positions
piece_list: list[Piece] = [
    Piece('rook','white','a1'), Piece('knight','white', 'b1'), Piece('bishop','white', 'c1'), Piece('queen','white', 'd1'), Piece('king','white', 'e1'), Piece('bishop','white', 'f1'), Piece('knight','white', 'g1'), Piece('rook','white', 'h1'),
    Piece('pawn','white', 'a2'), Piece('pawn','white', 'b2'), Piece('pawn','white', 'c2'), Piece('pawn','white', 'd2'), Piece('pawn','white', 'e2'), Piece('pawn','white', 'f2'), Piece('pawn','white', 'g2'), Piece('pawn','white', 'h2'),
    Piece('rook','black', 'a8'), Piece('knight','black', 'b8'), Piece('bishop','black', 'c8'), Piece('queen','black', 'd8'), Piece('king','black', 'e8'), Piece('bishop','black', 'f8'), Piece('knight','black', 'g8'), Piece('rook','black', 'h8'),
    Piece('pawn','black', 'a7'), Piece('pawn','black', 'b7'), Piece('pawn','black', 'c7'), Piece('pawn','black', 'd7'), Piece('pawn','black', 'e7'), Piece('pawn','black', 'f7'), Piece('pawn','black', 'g7'), Piece('pawn','black', 'h7'),
    ]

class PieceException(Exception):
    """An exception for pieces"""
class PieceNameException(PieceException):
    """If the piece's name is not in the index for the pieces"""
class PieceColorException(PieceException):
    """If the piece's color is not right"""

