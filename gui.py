import pygame

CELL_SIZE = 80
BOARD_SIZE = 8

WIDTH = CELL_SIZE * BOARD_SIZE
HEIGHT = CELL_SIZE * BOARD_SIZE

GREEN = (0, 128, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRID = (20, 20, 20)

# Este modulo solo gestiona la interfaz gráfica
class OteloGUI:

    def __init__(self, game):

        pygame.init()

        self.game = game

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))

        pygame.display.set_caption("Otelo")

    def draw_board(self):

        self.screen.fill(GREEN)

        for row in range(8):
            for col in range(8):

                rect = pygame.Rect(
                    col * CELL_SIZE,
                    row * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )

                pygame.draw.rect(
                    self.screen,
                    GRID,
                    rect,
                    1
                )

        board = self.game.get_board()

        for row in range(8):
            for col in range(8):

                piece = board[row][col]

                center = (
                    col * CELL_SIZE + CELL_SIZE // 2,
                    row * CELL_SIZE + CELL_SIZE // 2
                )

                radius = CELL_SIZE // 2 - 8

                if piece == 1:

                    pygame.draw.circle(
                        self.screen,
                        WHITE,
                        center,
                        radius
                    )

                elif piece == 2:

                    pygame.draw.circle(
                        self.screen,
                        BLACK,
                        center,
                        radius
                    )

        pygame.display.flip()