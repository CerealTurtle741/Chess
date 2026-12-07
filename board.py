from pathlib import Path
import json
import pygame
from dataclasses import dataclass, field
from pieces import Piece, piece_list


# Finding the path of the file so it works on all machines
base_dir = Path(__file__).resolve().parent
folder_dir = base_dir / 'board_data'
file_dir = folder_dir / 'slots.json'
# Loads the slot data in the form 'square (e.g a1)': [slot rect]
with open(file_dir) as f:
    BOARD_SLOTS: dict[str, list[int | float]] = json.load(f)


# A dataclass to store the data for a square on a chess board
@dataclass
class Slot:
    rect: pygame.Rect
    square: str # e.g 'a1'
    piece: Piece | None = None


@dataclass
class Board:
    # screen to be passed in as the surface to be drawn to
    screen: pygame.surface.Surface

    # initialise the list for the slots
    # field(default_factory=list[Slot]) is the way to make an empty list in a dataclass
    slot_list: list[Slot] = field(default_factory=list[Slot])

    # values for moving pieces
    moving_piece: Piece | None = None
    starting_rect: pygame.Rect | None = None
    starting_slot: Slot | None = None

    # as a dataclass has an __init__ built in any methods to populate fields should be run in the __post_init__
    def __post_init__(self) -> None:
        self.set_default()

    # makes th rects for the boards squares in the center of the screen
    def make_rect(self) -> None:
        for key, value in BOARD_SLOTS.items():
            x = value[0] + (self.screen.width - 8*60)/2
            y = value[1] + (self.screen.height - 8*60)/2
            width = value[2]
            height = value[3]
            self.slot_list.append(Slot(pygame.Rect(x, y, width, height), key))

    # adds a piece to a certain square
    # mainly for testing
    def add_piece(self, piece: Piece, pos: str) -> None:
        for slot in self.slot_list:
            if slot.square == pos:
                slot.piece = piece

    def set_default(self) -> None:
        del self.slot_list
        self.slot_list = []
        self.make_rect()
        for piece in piece_list:
            self.add_piece(piece, piece.starting_square)

    # gets the square hovered over by the mouse
    def get_slot(self) -> Slot | None:
        mouse = pygame.mouse.get_pos()
        for slot in self.slot_list:
            if slot.rect.collidepoint(mouse):
                return slot
        return None

    # moves a piece
    # first click selects the piece the second click places the piece
    # in future:
    #  - only move if legal
    def move_piece(self, event: pygame.event.Event) -> None:
        left_click: bool = event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
        if not left_click:
            return
        
        square = self.get_slot()
        if square is None:
            return

        piece_in_hand: bool = self.moving_piece is not None
        if not piece_in_hand:
            if square.piece is None:
                return
            self.moving_piece = square.piece
            self.starting_rect = square.rect
            self.starting_slot = square
            square.piece = None
        elif piece_in_hand:
            print(self.moving_piece.square)
            if square.piece is not None:
                if square.piece.color != self.moving_piece.color: # pyright: ignore[reportOptionalMemberAccess]
                    square.piece = self.moving_piece
                    self.moving_piece = None
                    return
                elif square.piece.color == self.moving_piece.color: # pyright: ignore[reportOptionalMemberAccess]
                    assert isinstance(self.starting_slot, Slot), 'Starting slot was never initialised\nError should not be reachable'
                    self.starting_slot.piece = self.moving_piece
                    self.moving_piece = square.piece
                    self.starting_rect = square.rect
                    square.piece = None
                    return
                return
            square.piece = self.moving_piece
            self.moving_piece = None
            return


    # method to capture all methods that require events from the main game loop e.g clicking buttons
    def player_input(self, event: pygame.event.Event) -> None:
        self.move_piece(event)

    # draws the pieces and squares in a chess board
    def draw(self) -> None:
        for i, slot in enumerate(self.slot_list):
            i += i//8
            if (i+1) % 2:
                pygame.draw.rect(self.screen, (74, 34, 9), slot.rect)
            else:
                pygame.draw.rect(self.screen, (255, 213, 186), slot.rect)
            if slot.piece is not None:
                self.screen.blit(slot.piece.image, slot.rect)
        if self.moving_piece is not None and self.starting_rect is not None:
            self.screen.blit(self.moving_piece.image, self.starting_rect)
            mask = pygame.mask.from_surface(self.moving_piece.image)
            outline = mask.outline()
            outline_image = pygame.Surface(self.moving_piece.rect.size).convert_alpha()
            outline_image.fill((0,0,0,0))
            for point in outline:
                outline_image.set_at(point, (255,0,0))
            self.screen.blit(outline_image, self.starting_rect)