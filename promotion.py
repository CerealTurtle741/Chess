from pieces import Piece
import pygame
from settings import PIECE_SIZE

queen = Piece('queen', 'white', '')
queen.rect = pygame.Rect(0, 0, PIECE_SIZE, PIECE_SIZE)
bishop = Piece('bishop', 'white', '')
bishop.rect = pygame.Rect(PIECE_SIZE, PIECE_SIZE, PIECE_SIZE, PIECE_SIZE)
knight = Piece('knight', 'white', '')
knight.rect = pygame.Rect(PIECE_SIZE, 0, PIECE_SIZE, PIECE_SIZE)
rook = Piece('rook', 'white', '')
rook.rect = pygame.Rect(0, PIECE_SIZE, PIECE_SIZE, PIECE_SIZE)


# @dataclass
class PromotionGui:
    def __init__(self, screen: pygame.Surface) -> None:
        self.screen = screen

        image_size = (PIECE_SIZE*2, PIECE_SIZE*2)
        self.image: pygame.Surface = pygame.Surface(image_size)
        self.image.fill((255,255,255))

        self.image.blit(queen.image, queen.rect)
        self.image.blit(knight.image, knight.rect)
        self.image.blit(rook.image, rook.rect)
        self.image.blit(bishop.image, bishop.rect)

        self.rect = self.image.get_rect()

        self.promotion = ''

    def promotion_selector(self, event: pygame.event.Event) -> None:
        left_click: bool = event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
        if not left_click:
            return
        mouse_pos = pygame.mouse.get_pos()
        if queen.rect.collidepoint(mouse_pos):
            print('queen')
            self.promotion = 'q'
        if bishop.rect.collidepoint(mouse_pos):
            print('bishop')
            self.promotion = 'b'
        if rook.rect.collidepoint(mouse_pos):
            print('rook')
            self.promotion = 'r'
        if knight.rect.collidepoint(mouse_pos):
            print('knight')
            self.promotion = 'n'
        

    def draw(self) -> None:
        self.screen.blit(self.image, self.rect)