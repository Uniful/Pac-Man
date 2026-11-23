import sys
import pygame

from src.config import ConfigLoader
from src.menu import Menu
from src.game import Game
from src.highscores import HighscoreTable


def main() -> None:
    """Check the arguments, load the config, and start the game."""
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py <config.json>", file=sys.stderr)
        sys.exit(1)
    path = sys.argv[1]
    if not path.lower().endswith(".json"):
        print(f"Error: '{path}' must be a json file", file=sys.stderr)
        sys.exit(1)
    loader = ConfigLoader(path)
    config = loader.load()
    if config is None:
        sys.exit(1)

    pygame.init()

    menu = Menu(config.highscore_filename)
    while True:
        choice = menu.run()
        if choice == "start":
            game = Game(config)
            game.run()

            if game.result == "quit":
                break
            if game.result == "menu":
                continue
            # Display result and optionally collect the player's name
            keep_running, name = menu.show_result(game.result, game.score)
            if not keep_running:
                break
            # Save qualifying highscore
            if name is not None:
                table = HighscoreTable(config.highscore_filename)
                table.load()
                if table.add(name, game.score):
                    table.save()

        elif choice == "highscores":
            if not menu.show_highscores():
                break
        elif choice == "instructions":
            if not menu.show_instructions():
                break
        elif choice == "exit":
            break

    pygame.quit()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted by user", file=sys.stderr)
        sys.exit(130)
