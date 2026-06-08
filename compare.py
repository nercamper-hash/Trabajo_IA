from otelo import Otelo

from mcts import uct_search as mcts_classic
from mcts_rn import uct_search as mcts_rn

ITERATIONS = 200

# Este archivo se encarga de comparar el rendimiento de MCTS clásico y MCTS con red neuronal en partidas entre ambos agentes. Se ejecutan varias partidas y se registran los resultados para obtener estadísticas finales.
def play_game(black_player, white_player):

    game = Otelo()

    while not game.is_terminal():

        if game.current_player == game.BLACK:
            move = black_player(game, ITERATIONS)
        else:
            move = white_player(game, ITERATIONS)

        # Si no hay movimiento, pasa turno
        if move is None:
            game.current_player = game.get_opponent(
                game.current_player
            )
            continue

        game.make_move(
            move[0],
            move[1],
            game.current_player
        )

    return game.winner_value()


classic_wins = 0
rn_wins = 0
draws = 0

NUM_GAMES = 25

print("==========================================")
print("MCTS clásico  vs Red neuronal")
print("==========================================")

for i in range(NUM_GAMES):

    print(f"Partida {i+1}/{NUM_GAMES}")

    result = play_game(
        mcts_classic,
        mcts_rn
    )

    if result == 1:
        classic_wins += 1
    elif result == -1:
        rn_wins += 1
    else:
        draws += 1

    print(
        f"Finalizada partida {i+1}/{NUM_GAMES} | "
        f"MCTS: {classic_wins} | RN: {rn_wins} | Empates: {draws}"
    )



print()
print("----------------------------")
print("RESULTADOS FINALES")
print("----------------------------")
print()

print("Victorias MCTS clásico:", classic_wins)
print("Victorias Red neuronal:", rn_wins)
print("Empates:", draws)

print()

print(
    "Porcentaje MCTS clásico:",
    classic_wins,
    "/",
    NUM_GAMES,
    "=",
    classic_wins * 100 / NUM_GAMES,
    "%"
)

print(
    "Porcentaje Red neuronal:",
    rn_wins,
    "/",
    NUM_GAMES,
    "=",
    rn_wins * 100 / NUM_GAMES,
    "%"
)