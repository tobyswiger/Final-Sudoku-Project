import pygame
from cell import Cell, cell_size
from sudoku_generator import generate_sudoku

hardness = {"easy": 30, "medium": 40, "hard": 50}


class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty

        puzzle = generate_sudoku(9, hardness[difficulty])
        self.original_board = [row[:] for row in puzzle]  # for reset
        self.cells = [[Cell(puzzle[i][j], i, j, screen) for j in range(9)]for i in range(9)]
        self.selected_cell = None

    def draw(self):
        for i in range(9):
            for j in range(9):
                self.cells[i][j].draw()

        for i in range(10):
            thickness = 4 if i % 3 == 0 else 1
            pos = i * cell_size
            pygame.draw.line(self.screen, (0, 0, 0), (0, pos), (self.width, pos), thickness)
            pygame.draw.line(self.screen, (0, 0, 0), (pos, 0), (pos, self.width), thickness)

        if self.selected_cell is not None:
            self.selected_cell.draw()

    def select(self, row, col):
        if self.selected_cell is not None:
            self.selected_cell.selected = False
        self.selected_cell = self.cells[row][col]
        self.selected_cell.selected = True

    def click(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.width:
            return (y // cell_size, x // cell_size)
        return None

    def move_selection(self, d_row, d_col):
        if self.selected_cell is None:
            self.select(0, 0)
            return
        row = max(0, min(8, self.selected_cell.row + d_row))
        col = max(0, min(8, self.selected_cell.col + d_col))
        self.select(row, col)

    def clear(self):
        cell = self.selected_cell
        if cell is not None and cell.editable:
            cell.set_cell_value(0)
            cell.set_sketched_value(0)

    def sketch(self, value):
        cell = self.selected_cell
        if cell is not None and cell.editable and cell.value == 0:
            cell.set_sketched_value(value)

    def place_number(self, value):
        cell = self.selected_cell
        if cell is not None and cell.editable:
            cell.set_cell_value(value)
            cell.set_sketched_value(0)

    def place_sketched(self):
        cell = self.selected_cell
        if cell is not None and cell.editable and cell.sketched_value != 0:
            self.place_number(cell.sketched_value)

    def reset_to_original(self):
        for r in range(9):
            for c in range(9):
                cell = self.cells[r][c]
                cell.set_cell_value(self.original_board[r][c])
                cell.set_sketched_value(0)

    def is_full(self):
        for i in range(9):
            for j in range(9):
                if self.cells[i][j].value == 0:
                    return False
        return True

    def update_board(self):
        self.board = [[self.cells[r][c].value for c in range(9)] for r in range(9)]

    def find_empty(self):
        for i in range(9):
            for j in range(9):
                if self.cells[i][j].value == 0:
                    return (i, j)
        return None

    def check_board(self):
        self.update_board()
        target = set(range(1, 10))
        for i in range(9):
            if set(self.board[i]) != target:
                return False
            if {self.board[r][i] for r in range(9)} != target:
                return False
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                box = {self.board[k][l] for k in range(i, i + 3) for l in range(j, j + 3)}
                if box != target:
                    return False
        return True