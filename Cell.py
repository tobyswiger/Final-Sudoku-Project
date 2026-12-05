import pygame

cell_size = 60


class Cell:

    def __init__(self, value, row, col, screen):
        self.value = value
        self.sketched_value = 0
        self.row = row
        self.col = col
        self.screen = screen
        self.selected = False
        self.editable = (value == 0)

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        x = self.col * cell_size
        y = self.row * cell_size

        if self.value != 0:
            font = pygame.font.Font(None, 48)
            color = (0, 0, 0) if not self.editable else (30, 60, 170)
            text = font.render(str(self.value), True, color)
            rect = text.get_rect(center=(x + cell_size // 2, y + cell_size // 2))
            self.screen.blit(text, rect)
        elif self.sketched_value != 0:
            font = pygame.font.Font(None, 28)
            text = font.render(str(self.sketched_value), True, (130, 130, 130))
            self.screen.blit(text, (x + 6, y + 4))

        if self.selected:
            pygame.draw.rect(self.screen, (255, 0, 0),
                             (x, y, cell_size, cell_size), 3)