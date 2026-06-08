import pygame

from otelo import Otelo
from gui import OteloGUI

USE_NEURAL_NETWORK = False # Si es True, el agente jugará con la red neuronal, si es False, jugará con MCTS clásico

if USE_NEURAL_NETWORK:
    from mcts_rn import uct_search
else:
    from mcts import uct_search

game = Otelo()

gui = OteloGUI(game)

mcts_player = game.WHITE

running = True

last_move_time = 0 #añadido solo para que se vea mejor las acciones y cambios realizados 
DELAY = 50 

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            
            if pygame.time.get_ticks() - last_move_time > DELAY:

                if game.current_player != mcts_player:  
                    x, y = pygame.mouse.get_pos()

                    col = x // 80
                    row = y // 80

                    game.make_move(
                        row,
                        col,
                        game.current_player
                    ) 
                    last_move_time = pygame.time.get_ticks() #añadido solo para que se vea mejor las acciones y cambios realizados 
                
    if (game.current_player == mcts_player):  
       
        if pygame.time.get_ticks() - last_move_time > DELAY:
            action = uct_search(game, 1000) #devuelve la accion 

            if action: 
                game.make_move(action[0], action[1], game.current_player)  
                last_move_time = pygame.time.get_ticks() #añadido solo para que se vea mejor las acciones y cambios realizados 


    gui.draw_board()

pygame.quit()