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

        board = self.board

        #Comprobar que la casilla donde se quiere colocar la ficha está vacía 
        if board[row][col] != self.EMPTY:
            return False

        opponent = self.get_opponent(player)

        #Recorremos las 8 direcciones desde la casilla donde se quiere colocar la ficha 
        for dr, dc in self.DIRECTIONS:

            r = row + dr
            c = col + dc

            #Comprobar que la casilla no se sale del tablero 
            if not (0 <= r < 8 and 0 <= c < 8):
                continue

            #Si la casilla adyacente no contiene una ficha del oponente descartamos esa dirección
            if board[r][c] != opponent:
                continue

            r += dr
            c += dc

            #Mientras que la casilla no se salga del tablero
            while 0 <= r < 8 and 0 <= c < 8:

                piece = board[r][c]

                #Si la casilla está vacía descartamos esa dirección
                if piece == self.EMPTY:
                    break

                #Si la casilla contiene una ficha del jugador actual, entonces el movimiento es válido
                if piece == player:
                    return True

                r += dr
                c += dc

        return False


    # Método para obtener una lista de movimientos legales para el jugador actual
    def legal_moves(self, player):

        moves = []

        opponent = self.get_opponent(player)

        for row in range(8):
            for col in range(8):

                #Si la casilla no está vacía lo descartamos directamente
                if self.board[row][col] != self.EMPTY:
                    continue

                vecino = False

                #Recorremos las 8 direcciones
                for dr, dc in self.DIRECTIONS:

                    #Calculamos la posición del vecino en esa dirección
                    r = row + dr
                    c = col + dc

                    #Comrpobamos si hay una ficha del oponente 
                    if (
                        0 <= r < 8
                        and
                        0 <= c < 8
                        and
                        self.board[r][c] == opponent
                    ):
                        vecino = True
                        break

                #Si no hay ningún vecino del oponente, entonces ese movimiento no es válido y lo descartamos directamente
                if not vecino:
                    continue

                if self.is_valid_move(row,col,player):
                    moves.append((row,col))

        return moves
    
    # Método para colocar una ficha en el tablero y voltear las fichas rivales
    def make_move(self, row, col, player):

        if not self.is_valid_move(row, col, player):
            return False

        board = self.board
        opponent = self.get_opponent(player)

        # Colocar la ficha
        board[row][col] = player

        # Revisar las 8 direcciones
        for dr, dc in self.DIRECTIONS:

            r = row + dr
            c = col + dc

            # La casilla adyacente debe ser del rival
            if not (0 <= r < 8 and 0 <= c < 8):
                continue

            if board[r][c] != opponent:
                continue

            # Avanzar hasta encontrar una ficha propia o salir del tablero
            rr = r
            cc = c

            while 0 <= rr < 8 and 0 <= cc < 8 and board[rr][cc] == opponent:
                rr += dr
                cc += dc

            # Si termina en una ficha propia, voltear todas las intermedias
            if (
                0 <= rr < 8
                and 0 <= cc < 8
                and board[rr][cc] == player
            ):

                while r != rr or c != cc:
                    board[r][c] = player
                    r += dr
                    c += dc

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

        for row in range(8):
            for col in range(8):

                if self.is_valid_move(row, col, player):
                    return True

        return False

 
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
    
    def clone(self): 
        new_game = Otelo()

        new_game.board = [row[:] for row in self.board]

        new_game.current_player = self.current_player

        return new_game