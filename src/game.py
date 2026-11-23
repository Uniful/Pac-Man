# game.py

import pygame
import time
import random

from src.config import Config, MAX_SEED
from src.direction import Direction
from src.maze import Maze
from src.renderer import Renderer
from src.player import Player
from src.pellets import Pellets
from src.ghost import Ghost, GhostState
from src.cheats import Cheats

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 0)


class Game:
    """One play session: levels, Pac-Man, ghosts, score and timers."""

    def __init__(self, config: Config) -> None:
        """Build the first level and prepare the window and timers.

        Args:
            config: Validated game configuration.
        """
        self.config: Config = config
        # Start with the first level
        self.level_index: int = 0
        level = self.config.level[self.level_index]
        self.remaining_time: float = float(self.config.level_max_time)

        # Maze
        self.rng = random.Random()
        self.maze: Maze = Maze(
            width=level.width,
            height=level.height,
            seed=self.config.seed,
        )

        # Player, starts at the middle bottom of the maze
        self.start_x: int = self.maze.width // 2 - 1 + (self.maze.width % 2)
        self.start_y: int = self.maze.height // 2
        self.player: Player = Player(self.start_x, self.start_y)
        self.lives: int = self.config.lives
        self.power_time: float = 0.0

        # Ghosts       # mickael
        self.ghosts: list[Ghost] = self.create_ghosts()

        # Pellets into all empty cells (excluding enclosed cells)
        self.pellets = Pellets(self.maze, (self.start_x, self.start_y))
        self.score: int = 0

        # Initialize pygame and the renderer
        pygame.init()
        self.renderer: Renderer = Renderer(self.maze)
        # Pac-Man moves approximately once every 150 milliseconds
        # independently of the frame rate
        # Rendering: approximately 60 frames per second
        # Pac-Man movement: approximately 6.7 cells per second
        # move_interval milliseconds
        self.move_interval: int = self.config.player_move_interval
        self.move_timer: float = 0.0
        self.ghost_timer: float = 0.0
        self.running: bool = True
        self.paused: bool = False
        self.result: str = "quit"

        # Cheat mode
        self.cheats: Cheats = Cheats()

    def create_ghosts(self) -> list[Ghost]:
        """Place one ghost in each corner of the current maze."""
        w, h = self.maze.width, self.maze.height
        list_ghost: list[Ghost] = []
        list_ghost.append(Ghost(0, 0, self.rng, index=0))
        list_ghost.append(Ghost(w - 1, 0, self.rng, index=1))
        list_ghost.append(Ghost(0, h - 1, self.rng, index=2))
        list_ghost.append(Ghost(w - 1, h - 1, self.rng, index=3))
        return list_ghost

    def check_pellets(self) -> bool:
        """Eat the pacgum under Pac-Man and add its points.

        A super pacgum makes the ghost edible.

        Returns:
            True if the last pacgum of the level was eaten.
        """
        position = (self.player.x, self.player.y)
        collected = self.pellets.collect(position)
        if collected == "regular":
            self.score += self.config.points_per_pacgum
        elif collected == "super":
            self.score += self.config.points_per_super_pacgum
            self.activate_power_mode()
        # True only when PacMan has collected a pellet and No pellets remain
        return collected is not None and self.pellets.is_empty()

    def next_level(self) -> None:
        """Go to the next level, or end the game with a victory."""
        self.level_index += 1
        if self.level_index >= len(self.config.level):
            self.result = "victory"
            self.running = False
            # display a victory screen instead of closing the game  !! TO DO
            return
        self.start_level()

    def start_level(self) -> None:
        """Build the current level with a random maze.

        Ghosts, pacgums, Pac-Man's position, timers
        and the level countdown are reset. Score, lives and cheats are kept.
        """
        level = self.config.level[self.level_index]
        seed = self.rng.randint(0, MAX_SEED)
        # Generate the maze for this level
        self.maze = Maze(
            width=level.width,
            height=level.height,
            seed=seed,
        )
        # Ghosts, one at each corner
        self.ghosts = self.create_ghosts()
        # Reset Pac-Man's position
        self.start_x = self.maze.width // 2 - 1 + (self.maze.width % 2)
        self.start_y = self.maze.height // 2
        self.player.reset(self.start_x, self.start_y)
        # Generate new pellets
        self.pellets = Pellets(self.maze, (self.start_x, self.start_y))
        # Update the renderer for the new maze
        self.renderer = Renderer(self.maze)
        # Reset movement timing
        self.ghost_timer = 0.0
        self.move_timer = 0.0
        # reset countdown for the new level
        self.remaining_time = float(self.config.level_max_time)
        # reset edible time power time
        self.power_time = 0.0

    # Run the game loop
    def run(self) -> None:
        """Run the game loop until the game ends or the player quits."""
        previous_time = time.monotonic()  # measure elapsed time in seconds
        while self.running:
            current_time = time.monotonic()
            dt = (current_time - previous_time) * 1000  # to milliseconds
            previous_time = current_time
            # Process keyboard and window events:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.result = "quit"
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    # Pause usins space key:
                    # toggles the Boolean: flips true/false to opposite
                    # False → True (pause), True → False (resume)
                    if event.key == pygame.K_SPACE:
                        self.paused = not self.paused
                        continue
                    # if paused, skip other events, only ESC and space possible
                    if self.paused:
                        if event.key == pygame.K_ESCAPE:
                            self.running = False
                            self.result = "menu"
                        continue
                    # arrows keys and cheat keys:
                    direction = self.get_direction(event.key)
                    if direction is not None:
                        self.player.set_direction(direction)
                    else:
                        self.handle_cheat_key(event.key)
            if not self.running:
                break
            # when paused:
            if self.paused:
                self.renderer.draw_pause()
                paused_text = [
                    "! PAUSED !",
                    "SPACE -",
                    " to resume.",
                    "ESC -",
                    " main menu",
                ]
                start_x = (self.maze.width - 5) // 2 * 32 + 32
                start_y = (self.maze.height - 5) // 2 * 32
                y = start_y + 20
                for line in paused_text:
                    surface = self.renderer.font.render(line, True, YELLOW)
                    self.renderer.screen.blit(surface, (start_x, y))
                    y += 25
                pygame.display.flip()
                time.sleep(0.03)
                continue  # loop starts another iteration without update(dt)
            # regular update situation
            self.update(dt)
            if not self.running:
                break

            # draw the current state of the game
            self.renderer.screen.fill("black")
            self.renderer.draw_hud(score=self.score,
                                   level=self.level_index + 1,  # idx from 0
                                   lives=self.lives,
                                   t=self.remaining_time,
                                   cheats=self.cheats.labels())
            self.renderer.draw_maze()
            self.renderer.draw_pellets(self.pellets.regular,
                                       self.pellets.super)
            self.renderer.draw_player(self.player.x,
                                      self.player.y,
                                      self.player.direction)
            self.renderer.draw_ghosts(self.ghosts)

            # Display the newly rendered frame on the screen
            pygame.display.flip()
            time.sleep(1 / 60)
        # pygame.quit()

    def get_direction(self, key: int) -> Direction | None:
        """Convert an arrow key to a direction.

        Args:
            key: pygame key code of the pressed key.

        Returns:
            The matching direction or None for any other key.
        """
        if key == pygame.K_UP:
            return Direction.NORTH
        if key == pygame.K_DOWN:
            return Direction.SOUTH
        if key == pygame.K_LEFT:
            return Direction.WEST
        if key == pygame.K_RIGHT:
            return Direction.EAST
        return None

    def handle_cheat_key(self, key: int) -> None:
        """Apply a cheat for keys 1 to 5 (peer review helpers).

        Args:
            key: pygame key code of the pressed key.
        """
        if key in (pygame.K_1, pygame.K_KP1):
            self.cheats.toggle_invincible()
        elif key in (pygame.K_2, pygame.K_KP2):
            self.cheats.toggle_frozen()
        elif key in (pygame.K_3, pygame.K_KP3):
            self.cheats.toggle_fast()
        elif key in (pygame.K_4, pygame.K_KP4):
            self.next_level()
        elif key in (pygame.K_5, pygame.K_KP5):
            self.lives += 1

    def ghost_cells(self) -> list[tuple[int, int]]:
        """Return the current cell of every ghost."""
        ghost_pos: list[tuple[int, int]] = []
        """Return the current cell of every ghost."""
        for ghost in self.ghosts:
            ghost_pos.append((ghost.x, ghost.y))
        return ghost_pos

    def update(self, dt: float) -> None:
        """Advance the game by dt milliseconds.

        Updates the level timer, moves Pac-Man
        and the ghosts at their own pace.

        Args:
            dt: Time elapsed since the last frame, in milliseconds.
        """

        # Update level countdown (dt is in milliseconds)
        self.remaining_time -= dt / 1000
        if self.remaining_time <= 0:
            self.remaining_time = 0
            self.result = "timeout"
            self.running = False  # temporary !!! later to handle timeout
            return

        # Update power mode countdown
        # max(0.0, ...) prevents the timer from becoming negative
        if self.power_time > 0:
            self.power_time = max(0.0, self.power_time - dt / 1000)

        # Update pacman movement
        interval = self.cheats.player_interval(self.move_interval)
        self.move_timer += dt
        while self.move_timer >= interval:
            self.move_timer -= interval
            player_from = (self.player.x, self.player.y)
            moved = self.player.move(self.maze)
            if self.check_collisions(player_from, self.ghost_cells()):
                return
            if moved and self.check_pellets():
                print("in update: level complete!")  # TO DELETE !!!
                self.next_level()
                return  # Level complete, exit update to start next level

        # Ghost timer (frightened, eaten follow real time)
        for ghost in self.ghosts:
            ghost.update(dt)

        # Ghosts move one cell every ghost_move_interval ms
        if self.cheats.frozen:
            self.ghost_timer = 0.0
            return
        self.ghost_timer += dt
        while self.ghost_timer >= self.config.ghost_move_interval:
            self.ghost_timer -= self.config.ghost_move_interval
            ghost_from = self.ghost_cells()
            target = (self.player.x, self.player.y)
            distances = self.maze.distance_map(target)
            for ghost in self.ghosts:
                ghost.move(self.maze, distances)
            if self.check_collisions(target, ghost_from):
                return

    def check_collisions(self, player_from: tuple[int, int],
                         ghosts_from: list[tuple[int, int]]) -> bool:
        """Handle every contact between Pac-Man and a ghost.

        Args:
            player_from: player's cell before the last step.
            ghosts_from: each ghost' cell before the last step.

        Returns:
            True if Pac-Man was caught (position was reset)."""

        player_now = self.player.x, self.player.y
        for ghost, ghost_from in zip(self.ghosts, ghosts_from):
            if ghost.state == GhostState.EATEN:
                continue
            ghost_now = ghost.x, ghost.y
            same_cell = (ghost_now == player_now)
            crossed = (ghost_now == player_from) and (ghost_from == player_now)
            if not (same_cell or crossed):
                continue
            if ghost.state == GhostState.FRIGHTENED:
                ghost.eaten(self.config.ghost_respawn_delay * 1000)
                self.score += self.config.points_per_ghost
            elif self.cheats.invincible:
                continue
            else:
                self.player_caught()
                return True
        return False

    def player_caught(self) -> None:
        """Remove a life then restart the positions or end the game."""
        self.lives -= 1
        self.power_time = 0.0
        if self.lives <= 0:
            self.result = "game_over"
            self.running = False
            return
        self.player.reset(self.start_x, self.start_y)
        for ghost in self.ghosts:
            ghost.reset()
        self.ghost_timer = 0.0

    def activate_power_mode(self) -> None:
        """Make every ghost edible for edible_duration_seconds."""
        self.power_time = float(self.config.edible_duration)
        for ghost in self.ghosts:
            ghost.frighten(self.config.edible_duration * 1000)
