# Software Architecture

## 1. Overview

Pac-Man is a Python application using Pygame for graphics and keyboard input.

The game is organized into separate modules responsible for configuration, maze generation, gameplay, rendering, menus, and highscore persistence.

The application is launched from the command line:

```bash
python3 pac-man.py config.json
```

The entry point is `pac-man.py`, as required by the subject.

## 2. Project Structure

```text
pacman/
│
├── pac-man.py            # Application entry point
├── config.json           # Game configuration
├── pyproject.toml        # Dependencies and project metadata
├── uv.lock               # Locked dependency versions
├── Makefile              # Development commands
├── README.md             # Installation and usage instructions
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── config.py         # Configuration loading and validation
│   ├── game.py           # Main game logic and game loop
│   ├── maze.py           # Maze generation and pathfinding
│   ├── direction.py      # Movement directions and wall values
│   ├── player.py         # Player movement and position
│   ├── pellets.py        # Regular and super-pacgums
│   ├── ghost.py          # Ghost behavior and movement
│   ├── renderer.py       # Graphics and HUD
│   ├── highscores.py     # Highscore persistence
│   ├── cheats.py         # Evaluation cheat controls
│   └── menu.py           # Menus and result screens
│
├── assets/               # PNG sprites and graphical resources
│
├── vendor/
│   └── mazegenerator-2.1.0-py3-none-any.whl
│
├── data/
│   └── leaderboard.json  # Saved highscores
│
├── tests/                # Automated tests
│
└── docs/                 # Project management documentation
    ├── architecture.md
    ├── decisions.md
    └── risks.md
```

The project structure separates the game implementation from resources, tests, and documentation.

## 3. Module Relationships

```text
                       pac-man.py
                           |
                           v
                     ConfigLoader
                     (config.py)
                           |
                           v
                      Config
                           |
                           v
                     Main Menu
                     (menu.py)
                           |
                           v
                        Game
                      (game.py)
                           |
          +----------------+----------------+
          |                |                |
          v                v                v
         Maze            Player           Ghosts
      (maze.py)       (player.py)       (ghost.py)
          |                |                |
          |                |                |
    MazeGenerator          |                |
          |                |                |
          +----------------+----------------+
                           |
                           v
                      Game State
                           |
                   +-------+-------+
                   |               |
                   v               v
                Pellets         Renderer
              (pellets.py)    (renderer.py)
                                   |
                                   v
                              Game Window

              Game result / final score
                           |
                           v
                          Menu
                           |
                           v
                    HighscoreTable
                    (highscores.py)
                           |
                           v
                    leaderboard.json
```

This diagram illustrates the main responsibilities and flow of the application rather than every individual Python import.

## 4. Main Components

### Configuration — `config.py`

`ConfigLoader` reads the configuration file, removes supported comments, parses JSON, validates values, and applies defaults when appropriate.

Configuration values are represented using the `Config` and `LevelConfig` dataclasses.

The configuration controls the number of lives, maze sizes, game speed, scoring, timers, and highscore filename.

### Maze — `maze.py`

The `Maze` class integrates the provided A-Maze-ing library.

It stores the maze as a two-dimensional grid of wall bitmasks.

The four directions are represented by:

```text
NORTH = 1
EAST  = 2
SOUTH = 4
WEST  = 8
```

The `can_move()` method validates movement by checking maze boundaries and walls in both adjacent cells.

The `distance_map()` method uses breadth-first search (BFS) to calculate shortest distances through the maze.

### Player — `player.py`

The `Player` class stores Pac-Man's position and movement direction.

It also remembers the direction requested by the player.

When a requested turn is blocked, Pac-Man continues moving in the current direction when possible.

### Ghosts — `ghost.py`

The `Ghost` class manages ghost positions, movement directions, and behavior.

Ghosts can be in three states:

- `NORMAL`: Chase or wander through the maze.
- `FRIGHTENED`: Move away from Pac-Man and become edible.
- `EATEN`: Return to their starting positions and wait before respawning.

Ghost movement uses the maze's BFS distance map to choose directions.

Different probabilities of random movement create variation between ghosts.

### Pellets — `pellets.py`

The `Pellets` class manages regular and super-pacgums.

Regular pacgums are placed in maze cells that have at least one valid movement direction, excluding Pac-Man's initial position and the super-pacgum positions.

Super-pacgums are placed in the four corners.

The `collect()` method removes a collected pacgum and identifies its type.

### Game — `game.py`

The `Game` class coordinates the gameplay.

Its responsibilities include:

- Creating levels and initializing game objects.
- Processing keyboard events.
- Updating player and ghost movement.
- Detecting collisions.
- Managing scoring, lives, and timers.
- Handling super-pacgum effects.
- Managing level transitions.
- Applying cheat controls.
- Determining game results.

The game uses elapsed time to control movement independently from the rendering frequency.

### Renderer — `renderer.py`

The `Renderer` class displays the current game state using Pygame.

It draws:

- Maze walls.
- Pac-Man.
- Ghosts.
- Regular and super-pacgums.
- Score, level, lives, and remaining time.
- Active cheat indicators.
- The pause overlay.

Graphical resources are loaded during renderer initialization and reused during drawing.

The renderer does not control the game rules.

### Menu — `menu.py`

The `Menu` class manages the user interface outside active gameplay.

It provides:

- Main menu.
- Highscore display.
- Instructions.
- Game-over, victory, and timeout screens.
- Highscore name entry.

The menu returns the player's selections to the application entry point.

### Highscores — `highscores.py`

The `HighscoreTable` class loads, validates, sorts, and saves scores.

Scores are stored in JSON format.

Only the ten highest scores are retained.

### Cheats — `cheats.py`

The `Cheats` class stores the state of the evaluation cheat options.

These include invincibility, frozen ghosts, and faster player movement.

The game also supports skipping levels and adding lives for testing.

## 5. Game Flow

```text
                     START APPLICATION
                            |
                            v
                    Load configuration
                            |
                            v
                        MAIN MENU
                            |
             +--------------+--------------+
             |              |              |
             v              v              v
         START GAME     HIGHSCORES     INSTRUCTIONS
             |              |              |
             v              +------+-------+
          GAME LOOP                |
             |                     |
             |                     v
             |                 MAIN MENU
             |
             +---- SPACE ----> PAUSED
             |                   |
             |                   +--- SPACE ---> RESUME
             |                   |
             |                   +--- ESC -----> MAIN MENU
             |
             +--- All lives lost ---> GAME OVER
             |
             +--- Time expires -----> TIME IS UP
             |
             +--- All levels done --> YOU WIN
                                       
                  GAME RESULT SCREEN
                            |
                            v
                  Does score qualify?
                       /         \
                     YES          NO
                      |            |
                      v            |
                  Enter name       |
                      |            |
                      v            |
                  Save highscore   |
                      |            |
                      +------+-----+
                             |
                             v
                         MAIN MENU
```

The player may also close the application from the menu or game window.

## 6. Game Loop

The `Game` class controls the main gameplay loop.

Its main stages are:

1. Process keyboard and window events.
2. Calculate elapsed time.
3. Update gameplay if the game is not paused.
4. Draw the current game state.
5. Display the updated frame.

Movement is time-based rather than frame-based.

Separate timers are used for player movement, ghost movement, and temporary effects.

This allows movement speeds to be configured independently.

## 7. Collision Handling

Collision detection is managed by `Game`.

The game checks whether Pac-Man and a ghost occupy the same cell or cross paths during movement.

Depending on the ghost's state and active cheats, a collision may:

- Reduce the player's remaining lives.
- Award points for eating a frightened ghost.
- Have no effect when invincibility is enabled.

When all lives are lost, the game ends.

## 8. Design Principles

The architecture follows several principles.

**Separation of responsibilities:** Each module has a defined purpose.

**Encapsulation:** Classes manage their own data and related operations.

**Reusability:** Maze movement validation and pathfinding can be reused by the player and ghosts.

**Maintainability:** Separate modules allow features to be changed without rewriting the entire application.

**Testability:** Configuration validation, maze movement, pathfinding, and score management can be tested independently from the graphical interface.

**Reproducibility:** Dependencies are managed with uv and recorded in `uv.lock`.

## 9. Related Documentation

Additional technical and project-management information is available in:

- `decisions.md` — Technical and organizational decisions.
- `risks.md` — Identified risks and mitigation strategies.

The GitHub project board, Issues, and Pull Requests provide evidence of task organization, implementation progress, and team collaboration.