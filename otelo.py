class Otelo:

# Constantes para representar el estado de cada celda del tablero
    EMPTY = 0 # Indica que no hay nadie ocupando esa celda
    WHITE = 1 # Indica que la celda está ocupada por una ficha blanca
    BLACK = 2 # Indica que la celda está ocupada por una ficha negra

    #Representa las 8 direcciones para colocar las fichas
    DIRECTIONS = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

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

    # Método que devuelve el juagdor actual del juego
    def get_current_player(self):
        return self.current_player
    
    # Método para comprobar que una casilla está dentro del tablero
    def inside_board(self, row, col):
     return 0 <= row < 8 and 0 <= col < 8
    
    # Método para obtener el oponente del jugador actual
    def get_opponent(self, player):

        if player == self.BLACK:
            return self.WHITE

        return self.BLACK
    
    # Método para comprobar si un movimiento es válido para el jugador actual
    def is_valid_move(self, row, col, player):

        # Debe estar dentro del tablero
        if not self.inside_board(row, col):
            return False

        # La casilla debe estar vacía
        if self.board[row][col] != self.EMPTY:
            return False

        opponent = self.get_opponent(player)

        # Revisar las 8 direcciones
        for dr, dc in self.DIRECTIONS:

            r = row + dr
            c = col + dc

            found_opponent = False

            # Debe haber al menos una ficha rival
            while self.inside_board(r, c) and self.board[r][c] == opponent:

                found_opponent = True

                r += dr
                c += dc

            # Después de las rivales debe aparecer una propia
            if (
                found_opponent
                and self.inside_board(r, c)
                and self.board[r][c] == player
            ):
                return True

        return False


    # Método para obtener una lista de movimientos legales para el jugador actual
    def legal_moves(self, player):

        moves = []

        for row in range(8):
            for col in range(8):

                if self.is_valid_move(row, col, player):
                    moves.append((row, col))

        return moves
    
    # Método para colocar una ficha en el tablero y voltear las fichas rivales
    def make_move(self, row, col, player):

        if not self.is_valid_move(row, col, player):
            return False

        opponent = self.get_opponent(player)

        # Colocar la ficha
        self.board[row][col] = player

        # Revisar las 8 direcciones
        for dr, dc in self.DIRECTIONS:

            r = row + dr
            c = col + dc

            pieces_to_flip = []

            # Guardar fichas rivales consecutivas
            while (
                self.inside_board(r, c)
                and self.board[r][c] == opponent
            ):

                pieces_to_flip.append((r, c))

                r += dr
                c += dc

            # Si terminamos en una ficha propia,
            # entonces todas las guardadas se voltean
            if (
                len(pieces_to_flip) > 0
                and self.inside_board(r, c)
                and self.board[r][c] == player
            ):

                for flip_r, flip_c in pieces_to_flip:
                    self.board[flip_r][flip_c] = player

        # Cambiar turno
        next_player = self.get_opponent(player)

        if self.has_moves(next_player):
            self.current_player = next_player

        elif self.has_moves(player):
            self.current_player = player

        else:
            self.current_player = next_player

        return True
    
    def count_pieces(self):

        black = 0
        white = 0

        for row in self.board:
            for cell in row:

                if cell == self.BLACK:
                    black += 1

                elif cell == self.WHITE:
                    white += 1

        return black, white
    
    def has_moves(self, player):

        return len(self.legal_moves(player)) > 0

 
    def is_terminal(self):

        return (
            not self.has_moves(self.BLACK)
            and
            not self.has_moves(self.WHITE)
        )

        
    def winner(self):

        black_count, white_count = self.count_pieces()

        if black_count > white_count:
            return self.BLACK

        elif white_count > black_count:
            return self.WHITE

        return 0

    

    def get_winner_text(self):

        winner = self.winner()

        if winner == self.BLACK:
            return "¡Ganan las negras!"

        elif winner == self.WHITE:
            return "¡Ganan las blancas!"

        return "¡Empate!"
    
    def winner_value(self):

        black_count, white_count = self.count_pieces()

        if black_count > white_count:
            return 1

        elif white_count > black_count:
            return -1

        return 0
    
    def winner_result(self, player):

        winner = self.winner()

        if winner == player:
            return 1

        elif winner == 0:
            return 0

        return -1