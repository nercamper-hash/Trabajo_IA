import pygame

CELL_SIZE = 80
BOARD_SIZE = 8

WIDTH = CELL_SIZE * BOARD_SIZE
HEIGHT = CELL_SIZE * BOARD_SIZE + 100

GREEN = (0, 128, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRID = (20, 20, 20)

LIGHT_GREEN = (50, 170, 50)
HIGHLIGHT = (255, 255, 100)


# Este módulo solo gestiona la interfaz gráfica
class OteloGUI:

    def __init__(self, game):

        pygame.init()

        self.game = game

        self.screen = pygame.display.set_mode(
            (WIDTH, HEIGHT)
        )

        pygame.display.set_caption("Otelo")

        self.font = pygame.font.SysFont(
            "Calibri",
            28,
            bold=True
        )

        self.big_font = pygame.font.SysFont(
            "Calibri",
            48,
            bold=True
        )

    def draw_board(self):

        # Fondo principal
        self.screen.fill(GREEN)

        show_moves = self.game.current_player == self.game.BLACK #para que solo se muestre la ayuda con el humano

        moves = self.game.legal_moves(
            self.game.current_player
        )

        # Dibujar tablero
        for row in range(8):
            for col in range(8):

                rect = pygame.Rect(
                    col * CELL_SIZE,
                    row * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )

                # Casillas válidas
                if show_moves and (row, col) in moves:

                    pygame.draw.rect(
                        self.screen,
                        LIGHT_GREEN,
                        rect
                    )

                    pygame.draw.rect(
                        self.screen,
                        WHITE,
                        rect,
                        4
                    )

                # Cuadrícula
                pygame.draw.rect(
                    self.screen,
                    GRID,
                    rect,
                    1
                )

        board = self.game.get_board()

        # Dibujar fichas
        for row in range(8):
            for col in range(8):

                piece = board[row][col]

                center = (
                    col * CELL_SIZE + CELL_SIZE // 2,
                    row * CELL_SIZE + CELL_SIZE // 2
                )

                radius = CELL_SIZE // 2 - 8

                if piece == self.game.WHITE:

                    pygame.draw.circle(
                        self.screen,
                        WHITE,
                        center,
                        radius
                    )

                elif piece == self.game.BLACK:

                    pygame.draw.circle(
                        self.screen,
                        BLACK,
                        center,
                        radius
                    )

        # Barra inferior
        pygame.draw.rect(
            self.screen,
            (30, 30, 30),
            (
                0,
                BOARD_SIZE * CELL_SIZE,
                WIDTH,
                100
            )
        )

        black_count, white_count = self.game.count_pieces()

        if self.game.current_player == self.game.BLACK:
            turn_text = "Turno: negras"
        else:
            turn_text = "Turno: blancas"

        # Texto del turno
        turn_surface = self.font.render(
            turn_text,
            True,
            WHITE
        )

        self.screen.blit(
            turn_surface,
            (20, BOARD_SIZE * CELL_SIZE + 30)
        )

        # Contador negras
        pygame.draw.circle(
            self.screen,
            BLACK,
            (420, BOARD_SIZE * CELL_SIZE + 45),
            14
        )

        black_text = self.font.render(
            str(black_count),
            True,
            WHITE
        )

        self.screen.blit(
            black_text,
            (445, BOARD_SIZE * CELL_SIZE + 28)
        )

        # Contador blancas
        pygame.draw.circle(
            self.screen,
            WHITE,
            (540, BOARD_SIZE * CELL_SIZE + 45),
            14
        )

        white_text = self.font.render(
            str(white_count),
            True,
            WHITE
        )

        self.screen.blit(
            white_text,
            (565, BOARD_SIZE * CELL_SIZE + 28)
        )

        # Pantalla de victoria
        if self.game.is_terminal():

            winner_text = self.game.get_winner_text()

            # Fondo oscuro semitransparente
            overlay = pygame.Surface(
                (550, 140)
            )

            overlay.set_alpha(210)

            overlay.fill(
                (20, 20, 20)
            )

            overlay_rect = overlay.get_rect(
                center=(
                    WIDTH // 2,
                    HEIGHT // 2 - 50
                )
            )

            self.screen.blit(
                overlay,
                overlay_rect
            )

            # Texto principal
            winner_surface = self.big_font.render(
                winner_text,
                True,
                WHITE
            )

            rect = winner_surface.get_rect(
                center=(
                    WIDTH // 2,
                    HEIGHT // 2 - 50
                )
            )

            # Sombra
            shadow_surface = self.big_font.render(
                winner_text,
                True,
                (40, 40, 40)
            )

            self.screen.blit(
                shadow_surface,
                (rect.x + 4, rect.y + 4)
            )

            # Contorno negro
            for dx in [-2, -1, 0, 1, 2]:
                for dy in [-2, -1, 0, 1, 2]:

                    if dx == 0 and dy == 0:
                        continue

                    outline_surface = self.big_font.render(
                        winner_text,
                        True,
                        BLACK
                    )

                    self.screen.blit(
                        outline_surface,
                        (
                            rect.x + dx,
                            rect.y + dy
                        )
                    )

            # Texto principal
            self.screen.blit(
                winner_surface,
                rect
            )

        pygame.display.flip()