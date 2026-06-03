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

        elif event.type == pygame.MOUSEBUTTONDOWN:

            x, y = pygame.mouse.get_pos()

            col = x // 80
            row = y // 80

            game.make_move(
                row,
                col,
                game.current_player
            )

    gui.draw_board()

pygame.quit()