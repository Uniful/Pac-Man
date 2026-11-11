import sys

from src.config import ConfigLoader
from src.game import Game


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
    print(config)

    game = Game(config)
    game.run()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted by user", file=sys.stderr)
        sys.exit(130)
