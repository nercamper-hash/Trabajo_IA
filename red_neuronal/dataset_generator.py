from mcts import uct_search
from otelo import Otelo
from red_neuronal.board import board_to_vector

ITERATIONS = 1000

# Genera un conjunto de entrenamiento utilizando partidas jugadas por UCT
def create_dataset(num_games):

    X = []   # Los diferentes tableros del juego 
    y = []   # Resultado asociado a cada tablero

    # Generamos las partidas
    for _ in range(num_games):

        game = Otelo()

        # Lista donde guardaremos (tablero, jugador activo)
        boards = []

        while not game.is_terminal():

            # UCT decide el mejor movimiento a realizar
            move = uct_search(game, ITERATIONS)

            # Si no hay movimiento, el jugador pasa turno
            if move is None:

                game.current_player = game.get_opponent(
                    game.current_player
                )

                continue

            # Aplicamos la jugada
            game.make_move(
                move[0],
                move[1],
                game.current_player
            )

            # Guardamos el estado resultante del tablero trás realizar la jugada 
            board_copy = [row[:] for row in game.board]

            # Guardamos también el jugador activo en ese estado
            boards.append(
                (
                    board_copy,
                    game.current_player
                )
            )

        # Resultado final de la partida
        result = game.winner_value()

        print("Resultado final:", result)

        # Etiquetamos todos los estados guardados
        for board, player in boards:

            X.append(
                board_to_vector(board)
            )

            #Guardamos el resultado asociado a cada tablero, teniendo en cuenta el jugador activo en ese momento. Si el resultado es empate, se etiqueta con 0. Si el jugador activo es el ganador, se etiqueta con 1, y si es el perdedor, se etiqueta con -1.
            if result == 0:
                y.append(0)

            elif player == game.BLACK:
                y.append(result)

            else:
                y.append(-result)

    return X, y