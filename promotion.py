from pieces import Piece
import pygame
from settings import PIECE_SIZE


# initialise the pieces at thee correct positions for the selector
queen = Piece('queen', 'white', '')
queen.rect = pygame.Rect(0, 0, PIECE_SIZE, PIECE_SIZE).move(0, 400)
bishop = Piece('bishop', 'white', '')
bishop.rect = pygame.Rect(PIECE_SIZE, PIECE_SIZE, PIECE_SIZE, PIECE_SIZE).move(0, 400)
knight = Piece('knight', 'white', '')
knight.rect = pygame.Rect(PIECE_SIZE, 0, PIECE_SIZE, PIECE_SIZE).move(0, 400)
rook = Piece('rook', 'white', '')
rook.rect = pygame.Rect(0, PIECE_SIZE, PIECE_SIZE, PIECE_SIZE).move(0, 400)


class PromotionGui:
    def __init__(self, screen: pygame.Surface) -> None:
        self.screen = screen

        image_size = (PIECE_SIZE*2, PIECE_SIZE*2)
        self.image: pygame.Surface = pygame.Surface(image_size)
        self.image.fill((255,255,255))

        self.rect = self.image.get_rect()

        self.promotion = ''
        self.promotion_piece: None | Piece = None

    # selects the piece from mouse clicks
    def promotion_selector(self, event: pygame.event.Event) -> None:
        left_click: bool = event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
        if not left_click:
            return
        mouse_pos = pygame.mouse.get_pos()
        if queen.rect.collidepoint(mouse_pos):
            self.promotion = 'q'
            self.promotion_piece = queen
        if bishop.rect.collidepoint(mouse_pos):
            self.promotion = 'b'
            self.promotion_piece = bishop
        if rook.rect.collidepoint(mouse_pos):
            self.promotion = 'r'
            self.promotion_piece = rook
        if knight.rect.collidepoint(mouse_pos):
            self.promotion = 'n'
            self.promotion_piece = knight
        

    def draw(self) -> None:
        # text for the promotion interface
        text = pygame.font.SysFont('Comic Sans MS', 18)
        promotion_text = text.render('Pawn Promotion', False, (255,255,255))
        promotion_rect = promotion_text.get_rect()
        promotion_rect.bottomleft = (0, 400)
        self.screen.blit(promotion_text, promotion_rect)

        # draw the pieces to the screen
        self.screen.blit(self.image, self.rect.move(0, 400))
        self.screen.blit(queen.image, queen.rect)
        self.screen.blit(knight.image, knight.rect)
        self.screen.blit(rook.image, rook.rect)
        self.screen.blit(bishop.image, bishop.rect)

        # when the promotion piece is selected draw an outline around thee piece
        if self.promotion_piece is not None:
            mask = pygame.mask.from_surface(self.promotion_piece.image)
            outline = mask.outline()
            outline_image = pygame.Surface(self.promotion_piece.rect.size).convert_alpha()
            outline_image.fill((0,0,0,0))
            for point in outline:
                outline_image.set_at(point, (255,0,0))
            self.screen.blit(outline_image, self.promotion_piece.rect)