import csv
import random
import time

from mcts import uct_search
from otelo import Otelo

def mcts_player(iterations):
    
    def player(game):
        return uct_search(game, iterations)

    return player

def random_player(game): 
    actions = game.legal_moves(game.current_player)

    if (len(actions) == 0): 
        return None
    
    return random.choice(actions)



def play_game(player_black, player_white):

    game = Otelo()

    start_time = time.perf_counter()

    total_moves = 0

    while not game.is_terminal():

        current_player = game.current_player

        if current_player == game.BLACK:
            action = player_black(game.clone())

        else:
            action = player_white(game.clone())

        if action is not None:

            game.make_move(action[0],action[1],current_player)

            total_moves += 1

        else:
            game.current_player = game.get_opponent(game.current_player)

    total_time = time.perf_counter() - start_time

    winner = game.winner()

    black_pieces, white_pieces = game.count_pieces()

    return {
        "winner": winner,
        "black_pieces": black_pieces,
        "white_pieces": white_pieces,
        "total_time": total_time,
        "total_moves": total_moves
    }


def save_results_csv(gameId, result): 
    with open("mcts1500vsMcts100.csv", "a", newline="") as file: 

        writer = csv.writer(file)

        writer.writerow([gameId, result["winner"],  
                        result["black_pieces"],
                        result["white_pieces"],
                        result["total_time"], 
                        result["total_moves"]])


def create_results_csv(): 
    with open("mcts1500vsMcts100.csv", "w", newline="") as file: 

        writer = csv.writer(file)

        writer.writerow(["gameId", "winner",  
                        "black_pieces",
                        "white_pieces",
                        "total_time", 
                        "total_moves"])             

def run_game():

    create_results_csv()

    mcts100 = mcts_player(100)
    mcts1000 = mcts_player(1500)

    mcts100_wins = 0
    mcts1000_wins = 0
    draws = 0

    game_id = 1

    # MCTS100 negras vs MCTS1000 blancas
    for _ in range(25):

        result = play_game(
            mcts100,
            mcts1000
        )

        save_results_csv(game_id, result)

        winner = result["winner"]

        if winner == Otelo.BLACK:
            mcts100_wins += 1
        elif winner == Otelo.WHITE:
            mcts1000_wins += 1
        else:
            draws += 1

        game_id += 1

    # MCTS1000 negras vs MCTS100 blancas
    for _ in range(25):

        result = play_game(
            mcts1000,
            mcts100
        )

        save_results_csv(game_id, result)

        winner = result["winner"]

        if winner == Otelo.BLACK:
            mcts1000_wins += 1
        elif winner == Otelo.WHITE:
            mcts100_wins += 1
        else:
            draws += 1

        game_id += 1

    print("\nRESULTADOS")
    print("----------------")
    print("Victorias MCTS100:", mcts100_wins)
    print("Victorias MCTS1000:", mcts1000_wins)
    print("Empates:", draws)

    print(
        "Porcentaje MCTS100:",
        round(100 * mcts100_wins / 200, 2),
        "%"
    )

    print(
        "Porcentaje MCTS1000:",
        round(100 * mcts1000_wins / 200, 2),
        "%"
    )


if __name__ == "__main__": 
    run_game()