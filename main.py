from python_chess_instal import Board, Move #Importing the chess library that will be used to create the chess board and pieces
import pygame
from sys import exit

# chess pieces from https://commons.wikimedia.org/wiki/File:ChessPiecesArray.png
SHEET = 'ChessPiecesArray.png'

# size of the screen
WIDTH = 800
HEIGHT = 800

pygame.init()
SCREEN: pygame.Surface = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Chess')

from board import Board
board = Board(SCREEN)

"""
 - castling and en passant do not work properly
 - promotions do not work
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
