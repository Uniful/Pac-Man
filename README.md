*This project has been created as part of the 42 curriculum by mbouyer and jaockova.*

# Pac-Man — Ghosts! More Ghosts!

## Description

Pac-Man is a Python game developed for the École 42 curriculum. The player navigates procedurally generated mazes, collects pacgums, avoids or eats ghosts, and tries to complete at least ten levels before running out of lives or time.

The project uses **Pygame** for its graphical interface and the supplied **A-Maze-ing** package to generate mazes. It includes four ghosts with differing movement behaviour, super-pacgums, score tracking, a persistent top-ten leaderboard, a pause screen, and evaluation cheat controls.

## Instructions

### Requirements

- Python **3.10 or newer**
- [uv](https://docs.astral.sh/uv/) — Python environment and dependency manager
- `make` (for the convenient Makefile commands)
- A system with a graphical desktop capable of running Pygame

### Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/Uniful/Pac-Man pacman
cd pacman
```

Install dependencies:

```bash
make install
```

This runs `uv sync --locked`, creates a local virtual environment (`.venv/`), and installs the dependency versions recorded in `uv.lock`. The provided A-Maze-ing wheel is stored in `vendor/` and installed automatically.

Without Make, you can run `uv sync --locked` directly.

### Launch

From the **project root**:

```bash
make run
```

Equivalent commands:

```bash
uv run python pac-man.py config.json
```

or:

```bash
source .venv/bin/activate
python pac-man.py config.json
```

The executable script expects one `.json` configuration-file argument. The `assets/` directory is loaded using project-relative paths, so launch from the project root.

### Controls

| Key | Action |
| --- | --- |
| Arrow keys | Move Pac-Man; navigate the main menu |
| Enter | Confirm menu selection; save a qualifying highscore name |
| Space | Pause / resume gameplay |
| Esc (while paused) | Abandon the current game and return to the main menu |
| Esc (menu subpages) | Return to the main menu |

To finish a level, collect every remaining pacgum and super-pacgum. Ghost contact costs a life unless the ghosts are edible or invincibility is enabled. Collecting a super-pacgum temporarily makes ghosts edible; eating one awards extra points. The game ends on victory, loss of all lives, or expiry of the level timer. The final score is shown and qualifying players may enter a name for the leaderboard.

**Peer-review cheat controls** (during gameplay):

| Key | Effect |
| --- | --- |
| `1` | Toggle invincibility |
| `2` | Freeze / unfreeze ghosts |
| `3` | Toggle faster Pac-Man movement |
| `4` | Skip to the next level |
| `5` | Add one life |

These keys are intended to help evaluators test later levels and game mechanics.

### Development commands

```bash
make lint          # flake8 and mypy
make lint-strict   # stricter checks on src/
make test          # pytest
make debug         # run under the Python debugger
make clean         # remove Python and test caches
make fclean        # clean and delete virtual environment
```

**Warning:** `make reset-scores` deletes the `data/` directory, including saved highscores.

## Configuration

The game reads `config.json` via `ConfigLoader` in `src/config.py`. The extension must be `.json`. Lines **beginning** with `#` or `//` are ignored; inline and block comments are not supported. Invalid or missing configuration values are replaced with documented defaults where supported, with warnings; unreadable or invalid JSON prevents startup.

An example of the important settings is:

```json
{
  "highscore_filename": "data/leaderboard.json",
  "lives": 3,
  "seed": 42,
  "level_max_time": 90,
  "edible_duration": 7,
  "ghost_respawn_delay": 5,
  "player_move_interval": 150,
  "ghost_move_interval": 750,
  "points_per_pacgum": 10,
  "points_per_super_pacgum": 50,
  "points_per_ghost": 200,
  "level": [
    {"width": 15, "height": 10},
    {"width": 18, "height": 10}
  ]
}
```

The example is abbreviated. The actual `config.json` defines ten levels. If fewer than ten valid levels are specified, the loader adds default levels to reach the minimum.

| Setting | Default | Meaning |
| --- | --- | --- |
| `highscore_filename` | `high_scores.json` | JSON file used to store the leaderboard; the supplied configuration uses `data/leaderboard.json` |
| `lives` | `3` | Initial lives |
| `seed` | `42` | Maze seed for the first level |
| `level_max_time` | `90` | Seconds available per level |
| `edible_duration` | `7` | Seconds ghosts remain edible after a super-pacgum |
| `ghost_respawn_delay` | `5` | Seconds before an eaten ghost respawns |
| `player_move_interval` | `150` | Milliseconds between Pac-Man moves |
| `ghost_move_interval` | `750` | Milliseconds between ghost moves |
| `points_per_pacgum` | `10` | Points for an ordinary pacgum |
| `points_per_super_pacgum` | `50` | Points for a super-pacgum |
| `points_per_ghost` | `200` | Points for eating an edible ghost |
| `level` | Minimum ten default levels of `14 × 10` | Level list; each item specifies a `width` and `height` |

Level dimensions, numeric settings, and other values are validated against the limits defined in `src/config.py`. There is **no `pacgum` count setting**: regular pacgums are placed automatically in traversable cells, with super-pacgums in the four maze corners.

## Highscore system

The game maintains a **top-ten leaderboard**, stored as JSON objects containing a player `name` and integer `score` (for example, `{"name": "jana", "score": 800}`).

- `HighscoreTable.load()` reads the configured file, skips malformed entries, sorts scores from highest to lowest, and retains at most ten entries in memory.
- A new score qualifies if it is positive and the table has fewer than ten entries, or if it **exceeds** the current tenth score.
- Names must contain **1–10 ASCII letters, digits or spaces** and cannot consist only of whitespace. Scores must be nonnegative integers.
- If a final score qualifies, the result screen accepts the name and `HighscoreTable.add()` validates and inserts it. `save()` writes the updated top ten to the configured JSON path, creating the parent directory when necessary.
- A missing leaderboard starts as an empty table; unreadable or malformed JSON is handled without crashing the game.

**Design choice:** Persisting only the ten highest scores keeps the stored data small and directly matches the subject's top-ten requirement. The menu and the game use the same configured leaderboard path.

## Maze Generation

The supplied `mazegenerator` wheel (`vendor/mazegenerator-2.1.0-py3-none-any.whl`) generates a maze for each level. `Maze` creates a `MazeGenerator` with the required width, height and seed, and stores its grid of wall bitmasks.

Each cell has four possible wall bits: **North = 1, East = 2, South = 4, West = 8**. `Maze.can_move()` checks both the current and neighbouring cells, including the maze boundaries. The renderer chooses among 16 pre-made `wall_00.png`–`wall_15.png` sprites according to the bitmask. A fully enclosed cell (`15`) is not traversable.

The first level uses the configured seed; subsequent levels generate new mazes using random seeds. `Maze.distance_map()` uses **breadth-first search (BFS)** to calculate shortest cell distances to a target, which helps ghosts chase or flee Pac-Man.

## Implementation

The game runs a Pygame event/render loop. The game measures elapsed time using `time.monotonic()`, accumulates movement time separately for Pac-Man and ghosts, and uses the elapsed duration to update the countdown and temporary ghost states. This keeps the movement intervals independent of the render loop's approximate frame rate.

Gameplay includes player movement and collision detection, regular and super-pacgum collection, ghost chase/flee/respawn states, scoring, level transitions, pause/resume, victory/game-over/timeout screens, cheat controls, and a persistent leaderboard. Graphical assets are pre-sized PNG files, rendered using loaded surfaces and `blit()` calls.

## General Software Architecture

The entry point, `pac-man.py`, loads and validates configuration, initializes Pygame, displays the `Menu`, starts a `Game`, and coordinates final-score saving and return to the menu.

```text
pac-man.py
  ├── ConfigLoader → Config and LevelConfig (src/config.py)
  ├── Menu (src/menu.py) → HighscoreTable (src/highscores.py)
  └── Game (src/game.py)
        ├── Maze (src/maze.py) → MazeGenerator
        ├── Player (src/player.py)
        ├── Ghost (src/ghost.py)
        ├── Pellets (src/pellets.py)
        ├── Renderer (src/renderer.py)
        ├── Cheats (src/cheats.py)
        └── Direction (src/direction.py)
```

`Game` owns game state and rules, while `Renderer` draws that state. `Player`, `Ghost`, and `Pellets` manage their respective movement or collection mechanics. `Maze` centralizes wall checks and shortest-path distances. `Menu` handles navigation and end-of-game presentation; `HighscoreTable` validates and stores scores.

## GitHub Project Management

The two-person team organized work through Git branches, GitHub Issues and Pull Requests, dividing the game into independently developed components and reviewing/merging changes. Project-management documents (including technical decisions and risk analysis) belong in [`docs/`](docs/). The repository's Issues and Pull Requests provide the implementation history.
https://github.com/users/Uniful/projects/2/views/1

## Resources and AI usage

**References and tools**

- [Python documentation](https://docs.python.org/3/)
- [Pygame documentation](https://www.pygame.org/docs/)
- [uv documentation](https://docs.astral.sh/uv/)
- [mypy documentation](https://mypy.readthedocs.io/)
- [pytest documentation](https://docs.pytest.org/)
- The supplied 42 **Pacman — Ghosts! More Ghosts!** subject and provided **A-Maze-ing** maze-generator wheel

**AI assistance:** ChatGPT was used during development for explanations of Python concepts and algorithms, advice on code organization, debugging and reviewing code, Git workflow guidance, and help preparing project documentation. Proposed changes were examined and adapted by the team; game behaviour was tested locally. AI-generated suggestions are not a substitute for understanding or verifying the implementation.

## Reproducibility, Packaging and public Deployment

The repository includes `pyproject.toml`, `uv.lock`, and the supplied maze-generator wheel so that `uv sync --locked` can reproduce the dependency environment. `.venv/` is created locally and is not committed.


A packaged Linux version of the game is available on itch.io:
https://unifull.itch.io/pacman-42
After extracting the archive, launch the game using `run.sh`.

