import sys
import pygame
from sudoku_board import Board

width = 540
height = 600
background = (255, 248, 235)
button_color = (230, 126, 34)
button_text = (255, 255, 255)

menu, game, win, lose = "menu", "game", "win", "lose"


def draw_button(screen, rect, label, font):
    pygame.draw.rect(screen, button_color, rect, border_radius = 8)
    text = font.render(label, True, button_text)
    screen.blit(text, text.get_rect(center = rect.center))


def draw_centered(screen, label, font, y, color=(0, 0, 0)):
    text = font.render(label, True, color)
    screen.blit(text, text.get_rect(center = (width // 2, y)))


def main():
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Sudoku")
    clock = pygame.time.Clock()

    title_font = pygame.font.Font(None, 80)
    sub_font = pygame.font.Font(None, 50)
    button_font = pygame.font.Font(None, 36)

    menu_buttons = {
        "easy": pygame.Rect(width // 2 - 80, 300, 160, 50),
        "medium": pygame.Rect(width // 2 - 80, 370, 160, 50),
        "hard": pygame.Rect(width // 2 - 80, 440, 160, 50),
    }
    reset_button = pygame.Rect(40, 548, 120, 40)
    restart_button = pygame.Rect(210, 548, 120, 40)
    exit_button = pygame.Rect(380, 548, 120, 40)
    end_button = pygame.Rect(width // 2 - 80, 380, 160, 50)

    state = menu
    board = None
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                running = False

            if state == menu and event.type == pygame.MOUSEBUTTONDOWN:
                for difficulty, rect in menu_buttons.items():
                    if rect.collidepoint(event.pos):
                        board = Board(width, height, screen, difficulty)
                        state = game

            elif state == game:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if reset_button.collidepoint(event.pos):
                        board.reset_to_original()
                    elif restart_button.collidepoint(event.pos):
                        state = menu
                    elif exit_button.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()
                    else:
                        pos = board.click(*event.pos)
                        if pos is not None:
                            board.select(*pos)

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        board.move_selection(-1, 0)
                    elif event.key == pygame.K_DOWN:
                        board.move_selection(1, 0)
                    elif event.key == pygame.K_LEFT:
                        board.move_selection(0, -1)
                    elif event.key == pygame.K_RIGHT:
                        board.move_selection(0, 1)
                    elif event.key in (pygame.K_BACKSPACE, pygame.K_DELETE):
                        board.clear()
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        board.place_sketched()
                    elif event.unicode and event.unicode in "123456789":
                        board.sketch(int(event.unicode))

                    if board.is_full():
                        state = win if board.check_board() else lose

            elif state in (win, lose) and event.type == pygame.MOUSEBUTTONDOWN:
                if end_button.collidepoint(event.pos):
                    if state == win:
                        pygame.quit()
                        sys.exit()
                    state = menu

        # ---------- drawing ----------
        screen.fill(background)

        if state == menu:
            draw_centered(screen, "Welcome to Sudoku", title_font, 120)
            draw_centered(screen, "Select Game Mode:", sub_font, 230)
            for difficulty, rect in menu_buttons.items():
                draw_button(screen, rect, difficulty.capitalize(), button_font)

        elif state == game:
            board.draw()
            draw_button(screen, reset_button, "Reset", button_font)
            draw_button(screen, restart_button, "Restart", button_font)
            draw_button(screen, exit_button, "Exit", button_font)

        elif state == win:
            draw_centered(screen, "Game Won!", title_font, 250, (30, 140, 60))
            draw_button(screen, end_button, "Exit", button_font)

        elif state == lose:
            draw_centered(screen, "Game Over :(", title_font, 250, (190, 40, 40))
            draw_button(screen, end_button, "Restart", button_font)

        pygame.display.flip()
        clock.tick(30)


if __name__ == "__main__":
    main()
