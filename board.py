from pathlib import Path

import json
import pygame
from dataclasses import dataclass, field
from pieces import Piece, piece_list
from promotion import PromotionGui
import chess


# chess board for move validation
chess_board = chess.Board()

# Finding the path of the file so it works on all machines
base_dir = Path(__file__).resolve().parent
file_dir = base_dir / 'squares.json'
# Loads the square data in the form 'square (e.g a1)': [square rect]
with open(file_dir) as f:
    BOARD_squareS: dict[str, list[int | float]] = json.load(f)


# A dataclass to store the data for a square on a chess board
@dataclass
class Square:
    rect: pygame.Rect
    square: str # e.g 'a1'
    piece: Piece | None = None


@dataclass
class Board:
    # screen to be passed in as the surface to be drawn to
    screen: pygame.Surface

    # initialise the list for the squares
    # field(default_factory=list[square]) is the way to make an empty list in a dataclass
    square_list: list[Square] = field(default_factory=list[Square], init=False, repr=False)

    # values for moving pieces
    # using field allows for other values to be excluded from the __init__
    moving_piece: Piece | None = field(default=None, init=False, repr=False)
    starting_rect: pygame.Rect | None = field(default=None, init=False, repr=False)
    starting_square: Square | None = field(default=None, init=False, repr=False)
    end_square: Square | None = field(default=None, init=False, repr=False)
    is_checkmate: bool = field(default=False, init=False, repr=False)


    def __post_init__(self) -> None:
        """
        as a dataclass has an __init__ built in 
        any methods to populate fields should be run in the __post_init__
        """
        self.set_default()
        self.promotion_gui = PromotionGui(self.screen)

    def make_rect(self) -> None:
        """
        makes the rects for the boards squares in the center of the screen
        """
        for key, value in BOARD_squareS.items():
            x = value[0] + (self.screen.width - 8*60)/2
            y = value[1] + (self.screen.height - 8*60)/2
            width = value[2]
            height = value[3]
            self.square_list.append(Square(pygame.Rect(x, y, width, height), key))

    def add_piece(self, piece: Piece | None, pos: str) -> None:
        """
        adds a piece to a certain square
        """
        for square in self.square_list:
            if square.square == pos:
                square.piece = piece

    def set_default(self) -> None:
        """
        sets the default positions of the pieces
        """
        # makes sure the list is empty
        self.square_list.clear()
        self.make_rect()
        for piece in piece_list:
            self.add_piece(piece, piece.starting_square)

    def get_square(self) -> Square | None:
        """
        gets the square hovered over by the mouse
        """
        mouse = pygame.mouse.get_pos()
        for square in self.square_list:
            if square.rect.collidepoint(mouse):
                return square
        return None
    
    def move_piece(self, event: pygame.event.Event) -> None:
        """
        first click selects the piece the second click places the piece
        clicking another piece of the same color changes the selected piece to that one
        """
        left_click: bool = event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
        if not left_click:
            return

        # gets the square that the mouse is currently hovering
        square = self.get_square()
        if square is None:
            return

        # if no piece is selected
        piece_in_hand: bool = self.moving_piece is not None
        if not piece_in_hand:
            # prevents oppenents pieces from being selected
            if square.piece and (square.piece.color == 'black' and chess_board.turn == chess.WHITE):
                return
            if square.piece and (square.piece.color == 'white' and chess_board.turn == chess.BLACK):
                return
            
            self.end_square = None
            if square.piece is None:
                return
            # sets moving piece to the selected piece
            # stores important info and then removes that piece from that square
            self.moving_piece = square.piece
            self.starting_rect = square.rect
            self.starting_square = square
            square.piece = None
        # if a piece is selected
        elif piece_in_hand:
            # tries the move safely
            # raises an exception if the move isnt legal
            assert isinstance(self.moving_piece, Piece), 'Moving piece is none \nShould not be reachable'
            pawn_promotion = self.moving_piece.piece_name == 'pawn' and (square.square[1] == '1' or square.square[1] == '8')
            if pawn_promotion:
                self.moving_piece.promote(self.promotion_gui.promotion)

            # resets the moving piece to the new piece
            same_color = None
            if square.piece:
                same_color = square.piece.color == self.moving_piece.color
            if same_color:
                assert isinstance(self.starting_square, Square), 'Starting square was never initialised\nError should not be reachable'
                self.starting_square.piece = self.moving_piece
                self.moving_piece = square.piece
                self.starting_rect = square.rect
                self.starting_square = square
                square.piece = None
                return
            

            assert isinstance(self.starting_square, Square), 'Piece starting in hand \nShould not be reachable'
            move = ''
            try:
                move = self.starting_square.square + square.square
                move += self.promotion_gui.promotion if pawn_promotion else ''
                self.castling_handler(move)
                self.en_passant_handler(move)
                chess_board.push_uci(move)
                
            except chess.IllegalMoveError:
                # resets piece at initial position
                self.starting_square.piece = self.moving_piece
                self.moving_piece = None
                self.starting_square =  None
                print(f'illegal: {move}')
                return
            
            except chess.InvalidMoveError:
                # only triggered by clicking a piece twice
                # thinks the piece is trying to move to itself
                print(f'invalid: {move}')
                return
            
            if square.piece is not None:
                same_color = square.piece.color == self.moving_piece.color
                # captures piece
                if not same_color:
                    square.piece = self.moving_piece
                    square.piece.square = square.square
                    self.moving_piece = None
                    return
                return

            square.piece = self.moving_piece
            square.piece.square = square.square
            self.moving_piece = None
            return

    def en_passant_handler(self, uci: str) -> None:
        """
        takes the uci move and checks if it is en passant
        if it is removes the correct piece based off color
        """
        assert isinstance(self.moving_piece, Piece), 'Moving piece should always be bound in en passant handler'
        move  = chess.Move.from_uci(uci)
        if not chess_board.is_en_passant(move):
            return
        end = uci[2:]
        file = end[0]
        rank = end[1]
        if self.moving_piece.color == 'black':
            rank = str(int(rank) + 1)
        if self.moving_piece.color == 'white':
            rank = str(int(rank) - 1)
        remove = file + rank
        self._piece_remover(remove)

    def _piece_remover(self, square: str) -> None:
        """
        removes a piece at a square
        """
        for squ in self.square_list:
            if square == squ.square:
                squ.piece = None

    def castling_handler(self, uci: str) -> None:
        assert isinstance(self.moving_piece, Piece), 'Moving piece should always be bound in castling handler'
        move = chess.Move.from_uci(uci)                
        if self.moving_piece.color == 'white':
            self._white_castling(move)
        if self.moving_piece.color == 'black':
            self._black_castling(move)

    def _white_castling(self, move: chess.Move) -> None:
        if chess_board.is_kingside_castling(move):
            self._castling_piece_mover('h1', 'f1')
        if chess_board.is_queenside_castling(move):
            self._castling_piece_mover('a1', 'd1')

    def _black_castling(self, move: chess.Move) -> None:
        if chess_board.is_kingside_castling(move):
            self._castling_piece_mover('h8', 'f8')
        if chess_board.is_queenside_castling(move):
            self._castling_piece_mover('a8', 'd8')

    def _castling_piece_mover(self, start: str, end: str) -> None:
        """
        Moves rooks to their correct squares after castling
        """
        temp = None
        for squ in self.square_list:
            if squ.square == start:
                temp = squ.piece
                squ.piece = None
        for squ in self.square_list:
            if squ.square == end:
                squ.piece = temp
    
    # method to capture all methods that require events from the main game loop e.g clicking buttons
    def player_input(self, event: pygame.event.Event) -> None:
        if not self.is_checkmate:
            self.move_piece(event)
            self.promotion_gui.promotion_selector(event)

    # method to collect board updates
    def update(self) -> None:
        self.is_checkmate = chess_board.is_checkmate()
        self.is_stalemate = chess_board.is_stalemate()
        self.is_insufficient_material = chess_board.is_insufficient_material()
        self.is_repetition = chess_board.is_fivefold_repetition()
        self.is_white_in_check = chess_board.is_check() and chess_board.turn == chess.WHITE
        self.is_black_in_check = chess_board.is_check() and chess_board.turn == chess.BLACK

    # draws the pieces and squares in a chess board
    def draw(self) -> None:
        if self._game_over_drawer():
            return
        self._in_check_drawer()
        self._board_drawer()
        self._piece_outline()
        self._turn_drawer()
        self.promotion_gui.draw()

    def _game_over_drawer(self) -> bool:
        # draws checkmate if the game is over
        if self.is_checkmate:
            text = pygame.font.SysFont('Comic Sans MS', 50)
            checkmate_surf = text.render('Game Over: Checkmate', True, (255,255,255))
            checkmate_rect = checkmate_surf.get_rect()
            checkmate_rect.center = self.screen.get_rect().center
            self.screen.blit(checkmate_surf, checkmate_rect)
            return True
        
        #draws stalmate if the game reaches a stalemate
        if self.is_stalemate:
            text = pygame.font.SysFont('Comic Sans MS', 50)
            stalemate_surf = text.render('Game Over: Stalemate', True, (255,255,255))
            stalemate_rect = stalemate_surf.get_rect()
            stalemate_rect.center = self.screen.get_rect().center
            self.screen.blit(stalemate_surf, stalemate_rect)
            return True
        
        #draws insufficent material if there isn't enough material to force a checkmate
        if self.is_insufficient_material:
            text = pygame.font.SysFont('Comic Sans MS', 50)
            insufficient_material_surf = text.render('Game Over: Insufficient Material', True, (255,255,255))
            insufficient_material_rect = insufficient_material_surf.get_rect()
            insufficient_material_rect.center = self.screen.get_rect().center
            self.screen.blit(insufficient_material_surf, insufficient_material_rect)
            return True
        
        #draws the game if the same possition is repeated 5 time in a row
        if self.is_repetition:
            text = pygame.font.SysFont('Comic Sans MS', 50)
            repetition_surf = text.render('Game Over: Stalemate by Repetition', True, (255,255,255))
            repetition_rect = repetition_surf.get_rect()
            repetition_rect.center = self.screen.get_rect().center
            self.screen.blit(repetition_surf, repetition_rect)
            return True
        return False

    def _in_check_drawer(self) -> None:
        #states if white is in check
        if self.is_white_in_check:
            text = pygame.font.SysFont('Comic Sans MS', 20)
            white_check_surf = text.render('White in check', True, (255,255,255))
            white_check_rect = white_check_surf.get_rect()
            white_check_rect.centerx = self.screen.get_rect().centerx
            white_check_rect.bottom = 100
            self.screen.blit(white_check_surf, white_check_rect)

        #states if black is in check
        #both check messages dont have a return statement so they can be drawn alongside the board
        if self.is_black_in_check:
            text = pygame.font.SysFont('Comic Sans MS', 20)
            black_check_surf = text.render('Black in check', True, (0,0,0))
            black_check_rect = black_check_surf.get_rect()
            black_check_rect.centerx = self.screen.get_rect().centerx
            black_check_rect.bottom = 100
            self.screen.blit(black_check_surf, black_check_rect)

    def _board_drawer(self) -> None:
        # draws pieces and board tiles
        for i, square in enumerate(self.square_list):
            i += i//8
            if (i+1) % 2:
                pygame.draw.rect(self.screen, (74, 34, 9), square.rect)
            else:
                pygame.draw.rect(self.screen, (255, 213, 186), square.rect)
            if square.piece is not None:
                self.screen.blit(square.piece.image, square.rect)

    def _piece_outline(self) -> None:
        # outline the selected piece
        if self.moving_piece is not None and self.starting_rect is not None:
            self.screen.blit(self.moving_piece.image, self.starting_rect)
            mask = pygame.mask.from_surface(self.moving_piece.image)
            outline = mask.outline()
            outline_image = pygame.Surface(self.moving_piece.rect.size).convert_alpha()
            outline_image.fill((0,0,0,0))
            for point in outline:
                outline_image.set_at(point, (255,0,0))
            self.screen.blit(outline_image, self.starting_rect)

    def _turn_drawer(self) -> None:
        # blits the current players turn to the screen for better indication of whos go it is
        if chess_board.turn == chess.WHITE:
            text = pygame.font.SysFont('Comic Sans MS', 50)
            turn_surf = text.render('White turn', True, (255,255,255))
            turn_rect = turn_surf.get_rect()
            turn_rect.centerx = self.screen.get_rect().centerx
            turn_rect.bottom = 80
            self.screen.blit(turn_surf, turn_rect)
        
        if chess_board.turn == chess.BLACK:
            text = pygame.font.SysFont('Comic Sans MS', 50)
            turn_surf = text.render('Black turn', True, (0,0,0))
            turn_rect = turn_surf.get_rect()
            turn_rect.centerx = self.screen.get_rect().centerx
            turn_rect.bottom = 80
            self.screen.blit(turn_surf, turn_rect)