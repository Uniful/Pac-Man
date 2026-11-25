# Technical Decisions

**Project:** Pac-Man — Ghosts! More Ghosts!  
**Team:** mbouyer and jaockova  
**Started:** 4 November 2026

This document records the main technical and organizational decisions made during the development of the Pac-Man project.

## 1. Team Organization

The project was developed by two team members, with responsibilities divided between them.

| Component | Responsible |
|---|---|
| Project structure and initial setup | Jana |
| CLI, configuration loading and validation | Mickael |
| Maze generator integration and movement validation | Jana |
| Rendering and graphical assets | Jana |
| Pacgums and super-pacgums | Jana |
| Menu, instructions and pause interface | Jana |
| Ghost movement and behavior | Mickael |
| Highscore management | Mickael |
| Cheat mode | Mickael |
| Game integration, testing and debugging | Both |

The team used Git branches and pull requests to develop features independently and integrate them into the main branch.

## 2. Development Environment

### Python 3.10+

**Decision:** Use Python 3.10 or newer.

**Reason:** Python 3.10 supports modern type annotations, including union types using `|`, and provides the language features needed by the project.

The `.python-version` file specifies the preferred local Python version for uv.

To test compatibility with Python 3.10:

```bash
uv python pin 3.10
uv sync
```

### uv — Dependency Management

**Decision:** Use `uv` to manage Python dependencies and virtual environments.

**Reason:** uv provides a simple and reproducible development environment.

Dependencies are declared in `pyproject.toml`, and their resolved versions are recorded in `uv.lock`.

The supplied maze generator is installed from a local wheel in the `vendor/` directory.

### Code Quality Tools

**Decision:** Use Flake8, mypy and pytest.

- **Flake8:** Checks code style and common programming errors according to PEP 8 conventions.
- **mypy:** Performs static type checking.
- **pytest:** Runs automated tests.

These tools help detect problems before integration and evaluation.

Reference: https://peps.python.org/pep-0008/

## 3. Project Management

**Decision:** Use GitHub Projects with a Kanban board.

**Reason:** GitHub Projects integrates directly with GitHub Issues, branches and Pull Requests.

This allows the team to:
- Divide work into manageable tasks.
- Assign responsibilities.
- Track development progress.
- Review changes before merging.
- Maintain a history of decisions and implementation.

## 4. Configuration Management

### Dataclasses Instead of Pydantic

**Decision:** Use Python dataclasses and custom validation functions.

**Reason:** The subject requires invalid configuration values to be replaced with defaults where applicable, rather than rejecting the entire configuration.

Dataclasses combined with `_get_int()` and `_get_str()` allow us to validate individual values and apply defaults.

This approach also avoids an additional dependency.

### JSON Configuration File

**Decision:** Require a configuration filename ending in `.json`.

**Reason:** It provides an explicit and predictable configuration format.

The application checks the filename extension before attempting to load the file.

### Comment Handling

**Decision:** Support full-line comments beginning with `#` or `//`.

**Reason:** The supplied configuration format allows comments, but standard JSON does not.

The loader removes supported comment lines before parsing the remaining JSON.

Inline comments and block comments are not supported.

This avoids implementing a more complex parser that must distinguish comments from characters inside JSON strings.

## 5. Maze Generation

### Supplied A-Maze-ing Library

**Decision:** Use the provided `mazegenerator` package.

**Reason:** The subject requires integration of this library for procedural maze generation.

The `Maze` class encapsulates the generator and provides an interface for movement validation and pathfinding.

### Wall Representation

**Decision:** Represent walls using bitmasks.

Each maze cell stores an integer representing its four possible walls:

| Direction | Value |
|---|---|
| North | 1 |
| East | 2 |
| South | 4 |
| West | 8 |

**Reason:** Bitwise operations provide a simple and efficient way to check walls.

`Maze.can_move()` checks both the current cell and its neighboring cell to ensure movement is valid.

### Maze Variation

**Decision:** Use the configured seed for the first level and generate random seeds for subsequent levels.

**Reason:** The first level is reproducible, while later levels provide varied gameplay.

## 6. Pacgums and Super-pacgums

**Decision:** Place regular pacgums automatically instead of using a fixed `pacgum` configuration value.

**Reason:** The number of pacgums should adapt to the size and structure of each generated maze.

Regular pacgums are placed in cells with at least one valid movement direction, excluding Pac-Man's starting position and the four super-pacgum positions.

Super-pacgums are placed in the four maze corners.

This simplifies configuration and avoids maintaining a separate pacgum count.

## 7. Graphics — Pygame

**Decision:** Use Pygame for graphics, keyboard handling and window management.

**Reason:** Pygame provides the functionality required for a graphical Python game.

The subject restricts graphical functions to those with functional equivalents in MiniLibX (MLX).

Therefore, we use a limited set of graphical operations and pre-sized PNG assets.

### Text Rendering

Pygame:

```python
font = pygame.font.Font(None, 28)
text = font.render("SCORE: 1250", True, "white")
screen.blit(text, (10, 10))
```

MiniLibX provides comparable text-display functionality through:

```c
mlx_string_put(mlx, win, 10, 20, 0xFFFFFF, "SCORE: 1250");
```

The implementations differ, but both display text in the graphical window.

### Sprites and Rendering

**Decision:** Use pre-sized PNG images and `blit()` operations.

**Reason:** This avoids runtime image scaling and simplifies rendering.

The renderer selects wall sprites according to their bitmasks and displays Pac-Man, ghosts and pacgums using their respective images.

## 8. Game Loop and Timing

**Decision:** Manage the main game loop explicitly in Python.

Unlike MiniLibX, where callbacks can be registered using `mlx_loop_hook()`, Pygame allows the application to control the event and rendering loop.

**Decision:** Use `time.monotonic()` to calculate elapsed time.

**Reason:** Game movement should not depend directly on the rendering frequency.

Separate timers control:
- Pac-Man movement.
- Ghost movement.
- Remaining level time.
- Temporary ghost states.

This allows the game to render frequently while maintaining independently configurable movement intervals.

## 9. Ghost Pathfinding

**Decision:** Use breadth-first search (BFS) to calculate shortest distances through the maze.

**Reason:** The maze is an unweighted grid, making BFS suitable for finding shortest paths.

`Maze.distance_map()` calculates distances from reachable cells to a target.

Ghosts use these distances to select movements toward Pac-Man or away from him when frightened.

Different probabilities of chasing or wandering provide variation between ghosts.

## 10. Highscore Management

**Decision:** Store highscores in JSON and retain only the ten highest scores.

**Reason:** This directly matches the subject's leaderboard requirement.

The highscore system:
- Validates player names and scores.
- Sorts entries by descending score.
- Retains at most ten entries.
- Handles missing or malformed highscore files.
- Saves results to the configured filename.

Names are limited to ten characters and may contain ASCII letters, digits and spaces.

The game displays a name-entry field when the final score qualifies for the leaderboard.

## 11. Software Architecture

**Decision:** Separate the project into modules with clearly defined responsibilities.

The main components are:

- `Game`: Game state, scoring, levels and collisions.
- `Maze`: Maze generation, wall validation and pathfinding.
- `Player`: Pac-Man movement.
- `Ghost`: Ghost behavior and state management.
- `Pellets`: Regular and super-pacgum management.
- `Renderer`: Graphical representation.
- `Menu`: Menu navigation and result screens.
- `HighscoreTable`: Score validation and persistence.
- `ConfigLoader`: Configuration loading and validation.
- `Cheats`: Evaluation cheat controls.

**Reason:** Separating responsibilities makes the code easier to understand, test, debug and maintain.

It also supports parallel development by the two team members.

## 12. Deployment and Packaging

**Decision:** Use a public gaming platform such as itch.io to distribute a free, unlisted game build.

**Reason:** The subject requires a functional packaged game that can be installed and launched by evaluators.

The packaging process must be reproducible using a script or specification included at the repository root.

The packaging implementation and final platform details are documented separately once completed.