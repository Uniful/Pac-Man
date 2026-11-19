# menu.py

import pygame
import time

from src.highscores import load_highscores

MENU_WIDTH = 640
MENU_HEIGHT = 480

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 0)


class Menu:
    """Display the main menu and return the selected action."""

    def __init__(self) -> None:
        self.screen = pygame.display.set_mode((MENU_WIDTH, MENU_HEIGHT))
        pygame.display.set_caption("Pac-Man")

        self.title_font = pygame.font.Font(None, 80)
        self.menu_font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

        self.options = [
            ("START GAME", "start"),
            ("HIGHSCORES", "highscores"),
            ("INSTRUCTIONS", "instructions"),
            ("EXIT", "exit"),]

        self.selected = 0

        # Load menu image
        self.title_img = pygame.image.load("assets/menu.png").convert_alpha()

    def draw(self) -> None:
        """Draw the main menu."""
        self.screen.fill(BLACK)

        # Title
        title = self.title_font.render("PAC-MAN", True, YELLOW)
        self.screen.blit(title, (80, 35))

        # Pac-Man and ghosts
        self.screen.blit(self.title_img, (80, 105))

        # Menu options
        for index, (label, _) in enumerate(self.options):
            if index == self.selected:
                text = f"> {label} <"
                color = YELLOW
            else:
                text = label
                color = WHITE
            surface = self.menu_font.render(text, True, color)
            text_y = 205 + index * 50
            self.screen.blit(surface, (80, text_y))

        # Keyboard instructions
        hint = self.small_font.render(
            "UP / DOWN: Select     ENTER: Confirm", True, WHITE)
        self.screen.blit(hint, (80, 435))

        pygame.display.flip()

    def run(self) -> str:
        """Handle menu events and return the selected action."""

        # Restore menu window dimensions after gameplay
        self.screen = pygame.display.set_mode(
            (MENU_WIDTH, MENU_HEIGHT)
        )

        while True:
            self.draw()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "exit"
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.selected = (self.selected - 1) % len(self.options)
                    elif event.key == pygame.K_DOWN:
                        self.selected = (self.selected + 1) % len(self.options)
                    elif event.key == pygame.K_RETURN:
                        return self.options[self.selected][1]
                    elif event.key == pygame.K_ESCAPE:
                        return "exit"

            time.sleep(0.03)

    def show_highscores(self) -> bool:
        """Display the top 10 scores until ESC is pressed."""
        scores = load_highscores()

        self.screen.fill(BLACK)

        # Title
        title = self.title_font.render("HIGHSCORES", True, YELLOW)
        self.screen.blit(title, (80, 25))

        # Display scores
        y = 110

        for index, entry in enumerate(scores, start=1):
            text = f"{index:2}. {entry['name']:<12} {entry['score']}"

            surface = self.small_font.render(text, True, WHITE)
            self.screen.blit(surface, (80, y))
            y += 30

        # Instructions
        hint = self.small_font.render(
            "ESC - Back to menu", True, YELLOW
        )
        self.screen.blit(hint, (80, 445))

        pygame.display.flip()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return True

            time.sleep(0.03)


    