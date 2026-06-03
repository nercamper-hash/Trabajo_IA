

class Otelo:

# Constantes para representar el estado de cada celda del tablero
    EMPTY = 0 # Indica que no hay nadie ocupando esa celda
    WHITE = 1 # Indica que la celda está ocupada por una ficha blanca
    BLACK = 2 # Indica que la celda está ocupada por una ficha negra

    #Función para inicializar el juego
    def __init__(self):
        # Se crea un tablero de 8x8 con todas las celdas vacías
        self.board = [[0 for _ in range(8)] for _ in range(8)]

        # Colocamos las fichas blancas y negras en su posición inicial 
        self.board[3][3] = self.WHITE
        self.board[3][4] = self.BLACK
        self.board[4][3] = self.BLACK
        self.board[4][4] = self.WHITE

        # El jugador que empieza la partida es el jugador de las fichas negras
        self.current_player = self.BLACK

    # Método que devuelve el tablero actual del juego
    def get_board(self):
        return self.board


 


        