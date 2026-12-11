import pygame
from sys import exit
# lazy imports import the required function/class when they are first called
# this is important as the board must be imported after pygame is initialised
lazy from board import Board

# chess pieces from https://commons.wikimedia.org/wiki/File:ChessPiecesArray.png
SHEET = 'ChessPiecesArray.png'

# size of the screen
WIDTH = 800
HEIGHT = 800

pygame.init()
SCREEN: pygame.Surface = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Chess')

board = Board(SCREEN)


"""
 - castling and en passant do not work properly
 - only queen promotion possible
 - when a piece gets captured it is overwritten 
   so could not be used in a captured piece list for example
 - opponents pieces can be selected when its not their turn
"""
def main():
    # Set up game loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running =False
            board.player_input(event)
        SCREEN.fill((150, 0, 100))
        board.update()
        board.draw()            
        pygame.display.update()
    pygame.quit()
    exit()

if __name__ == '__main__':
    main()
