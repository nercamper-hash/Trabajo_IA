import pygame

from otelo import Otelo
from gui import OteloGUI


game = Otelo()

gui = OteloGUI(game)

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    gui.draw_board()

pygame.quit()