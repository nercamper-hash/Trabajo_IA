import numpy as np


#Convierto un tablero del juego en un vector de características para la red neuronal
def board_to_vector(board):

    vector = []

    #Recorremos cada celda del tablero y añadimos su valor al vector
    for row in board:

        for cell in row:

            vector.append(cell)

    return np.array(vector, dtype=np.float32)