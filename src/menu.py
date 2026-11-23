# menu.py

import pygame
import time

from src.highscores import (HighscoreTable,
                            MAX_NAME_LENGTH,
                            is_valid_name)

MENU_WIDTH = 640
MENU_HEIGHT = 480

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 0)


class Menu:
    """Display the main menu and return the selected action."""

    def __init__(self, highscore_path: str) -> None:
        self.highscore_path = highscore_path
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
        table = HighscoreTable(self.highscore_path)
        table.load()
        scores = table.entries

        self.screen.fill(BLACK)

        # Title
        title = self.title_font.render("HIGHSCORES", True, YELLOW)
        self.screen.blit(title, (80, 25))

        # Display scores
        y = 110
        for index, entry in enumerate(scores, start=1):
            rank = self.small_font.render(f"{index:2}.", True, WHITE)
            name = self.small_font.render(f"{entry.name}", True, WHITE)
            score = self.small_font.render(f"{entry.score:<12}", True, WHITE)
            self.screen.blit(rank, (80, y))
            self.screen.blit(name, (120, y))
            self.screen.blit(score, (250, y))
            y += 30

        # Instructions
        hint = self.small_font.render("ESC - Back to menu", True, YELLOW)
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

    def show_instructions(self) -> bool:
        """Display game instructions until ESC is pressed."""
        self.screen.fill(BLACK)

        title = self.menu_font.render("INSTRUCTIONS", True, YELLOW)
        self.screen.blit(title, (80, 25))

        instructions = [
            "ARROW KEYS - Move Pac-Man",
            "Eat all pellets to complete a level.",
            "Avoid ghosts or lose a life.",
            "Super pellets make ghosts edible.",
            "Eat edible ghosts for extra points.",
            "Complete all levels to win!",
            "Press SPACE to pause.",
            "",
            "CHEAT MODE:",
            "1 - Invincibility",
            "2 - Freeze ghosts",
            "3 - Double speed",
            "4 - Skip level",
            "5 - Extra life",
        ]
        y = 85
        for line in instructions:
            surface = self.small_font.render(line, True, WHITE)
            self.screen.blit(surface, (80, y))
            y += 25

        hint = self.small_font.render("ESC - Back to menu", True, YELLOW)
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

    def ask_name(self, score: int) -> str | None:
        """Let the player type a name for a new highscore.

        Args:
            score: The score to display.

        Returns:
            The name typed, or None if the player pressed ESC.
        """
        name = ""
        while True:
            self.screen.fill(BLACK)
            lines = [
                ("NEW HIGHSCORE!", self.menu_font, YELLOW, 100),
                (f"SCORE: {score}", self.menu_font, WHITE, 160),
                (f"NAME: {name}_", self.menu_font, WHITE, 240),
                ("ENTER: Confirm   ESC: Skip", self.small_font, WHITE, 435),
            ]
            for text, font, color, y in lines:
                self.screen.blit(font.render(text, True, color), (80, y))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                if event.type != pygame.KEYDOWN:
                    continue
                if event.key == pygame.K_ESCAPE:
                    return None
                if event.key == pygame.K_RETURN and is_valid_name(name):
                    return name
                if event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif (len(name) < MAX_NAME_LENGTH
                        and (event.unicode.isalnum() or event.unicode == " ")):
                    name += event.unicode
            time.sleep(0.03)

    def show_result(self, result: str, score: int) -> tuple[bool, str | None]:
        """Display game result and optionally ask for a highscore name."""

        self.screen = pygame.display.set_mode((MENU_WIDTH, MENU_HEIGHT))

        # Check whether the score qualifies
        table = HighscoreTable(self.highscore_path)
        table.load()
        is_highscore = table.is_highscore(score)

        titles = {
            "game_over": "GAME OVER",
            "victory": "YOU WIN!",
            "timeout": "TIME IS UP!",
        }

        name = ""

        while True:
            self.screen.fill(BLACK)

            # Game result
            title = self.title_font.render(
                titles.get(result, "GAME OVER"), True, YELLOW
            )
            self.screen.blit(title, (80, 60))

            # Final score
            score_text = self.menu_font.render(
                f"FINAL SCORE: {score}", True, WHITE
            )
            self.screen.blit(score_text, (80, 160))

            if is_highscore:
                # Name entry
                lines = [
                    ("NEW HIGHSCORE!", 230),
                    (f"NAME: {name}_", 290),
                    ("ENTER: Save   ESC: Skip", 435),
                ]
            else:
                # Score does not qualify
                lines = [
                    ("You did not reach the Top 10.", 260),
                    ("ENTER: Return to Menu", 435),
                ]

            for text, y in lines:
                surface = self.small_font.render(text, True, YELLOW)
                self.screen.blit(surface, (80, y))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False, None

                if event.type != pygame.KEYDOWN:
                    continue

                if event.key == pygame.K_ESCAPE:
                    return True, None

                if event.key == pygame.K_RETURN:
                    if not is_highscore:
                        return True, None
                    if is_valid_name(name):
                        return True, name

                if is_highscore:
                    if event.key == pygame.K_BACKSPACE:
                        name = name[:-1]
                    elif (len(name) < MAX_NAME_LENGTH
                        and event.unicode.isascii()
                        and (event.unicode.isalnum()
                            or event.unicode == " ")):
                        name += event.unicode

            time.sleep(0.03)
