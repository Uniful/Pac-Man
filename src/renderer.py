"""The Renderer displays the maze, player, pellets, ghosts, and HUD.
It reads the game state but does not modify it.

All sprites are loaded once during initialization.
The maze is rendered using 32x32 pixel wall images.

For this first version:
cell-by-cell movement, not smooth pixel movement.

For example, pressing → moves Pac-Man from (3, 5) to (4, 5),
provided there is no wall.

Smooth animation can be added later if needed.
"""

import pygame
import math

from src.direction import Direction
from src.maze import Maze
from src.ghost import Ghost, GhostState

CELL_SIZE = 32
HUD_HEIGHT = 40 * 5  # score, level, lives, time, cheats


class Renderer:
    """Window and sprites used to draw one level."""

    def __init__(self, maze: Maze) -> None:
        """Open a window sized for the maze and load every sprite.

        Args:
            maze: The maze of the current level.
        """
        self.maze = maze
        self.screen = pygame.display.set_mode((
            maze.width * CELL_SIZE,
            maze.height * CELL_SIZE + HUD_HEIGHT,
        ))
        pygame.display.set_caption("Pac-Man")

        self.wall_images: dict[int, pygame.Surface] = {}
        for mask in range(16):  # 16 wall configurations (4 walls, 2^4=16)
            filename = f"assets/wall_{mask:02d}.png"
            image = pygame.image.load(filename).convert_alpha()  # transparent
            self.wall_images[mask] = image

        self.pacman_images: dict[Direction, pygame.Surface] = {}
        for direction in Direction:
            filename = f"assets/pacman_{direction.name.lower()}.png"
            image = pygame.image.load(filename).convert_alpha()
            self.pacman_images[direction] = image

        self.pellet_image: pygame.Surface = pygame.image.load(
            "assets/pellet.png").convert_alpha()

        self.super_pellet_image: pygame.Surface = pygame.image.load(
            "assets/super_pellet.png").convert_alpha()

        self.ghost_images: list[pygame.Surface] = []
        for color in ("red", "pink", "cyan", "orange"):
            image = pygame.image.load(
                f"assets/ghost_{color}.png").convert_alpha()
            self.ghost_images.append(image)

        self.fill_image: pygame.Surface = pygame.image.load(
            "assets/fill.png").convert_alpha()

        self.font = pygame.font.Font(None, 28)

    def draw_maze(self) -> None:
        """Draw the wall sprite of every cell.

        A wall shared by two adjacent cells is drawn twice,
        on each side.
        """
        for y in range(self.maze.height):
            for x in range(self.maze.width):
                walls = self.maze.grid[y][x]
                self.screen.blit(
                    self.wall_images[walls],
                    (x * CELL_SIZE, y * CELL_SIZE)
                )

    def draw_player(self, x: int, y: int, direction: Direction | None) -> None:
        """Draw Pac-Man facing its direction.

        Args:
            x: Column of Pac-Man,
            y: Row of Pac-Man.
            direction: Current direction or None
                (drawn facing north)."""
        if direction is None:
            direction = Direction.NORTH  # default direction if none provided
        image = self.pacman_images[direction]

        self.screen.blit(image, (x * CELL_SIZE, y * CELL_SIZE))

    def draw_pellets(self,
                     regular: set[tuple[int, int]],
                     super_pellets: set[tuple[int, int]]) -> None:
        """Draw the remaining pacgums and super pacgums.

        Args:
            regular: Cells with a regular pacgum.
            super_pellets: Cells with a super pacgum.
        """
        for x, y in regular:
            self.screen.blit(self.pellet_image, (x * CELL_SIZE, y * CELL_SIZE))
        for x, y in super_pellets:
            self.screen.blit(
                self.super_pellet_image, (x * CELL_SIZE, y * CELL_SIZE))

    def draw_ghosts(self, ghosts: list[Ghost]) -> None:
        """Draw each ghost with the sprite of its color.

        Eaten ghosts are not drawn, frightened ghosts blink.
        """
        for ghost in ghosts:
            if ghost.state == GhostState.EATEN:
                continue
            if ghost.state == GhostState.FRIGHTENED:
                if int(ghost.state_timer // 200) % 2 == 0:
                    continue
            image = self.ghost_images[ghost.index % len(self.ghost_images)]
            self.screen.blit(image, (ghost.x * CELL_SIZE, ghost.y * CELL_SIZE))

    def draw_hud(self, score: int,
                 level: int,
                 lives: int,
                 t: float,
                 cheats: list[str] | None = None) -> None:
        """Draw score, level, lives, time and active cheats.

        Args:
            score: Current score.
            level: Current level, counted from 1.
            lives: Remaining lives.
            t: Remaining time for the level, in seconds.
            cheats: Names of the active cheats (hidden when empty).
        """
        sec = math.ceil(t)  # ceil = ceiling : 74.8 => 75
        # text = f"SCORE:{score} LEVEL:{level} LIVES:{lives} TIME: {sec}"
        texts = [  # pygame.font.render() does not support multiline text
            f"SCORE: {score}",  # so list is made and rendering in for loop
            f"LEVEL: {level}",
            f"LIVES: {lives}",
            f"TIME: {sec}",
        ]
        y = self.maze.height * CELL_SIZE + 8
        for text in texts:
            surface = self.font.render(text, True, "white")
            self.screen.blit(surface, (10, y))
            y += 40
        if cheats:
            text = "CHEAT: " + " ".join(cheats)
            surface = self.font.render(text, True, "red")
            self.screen.blit(surface, (10, y))

    def draw_pause(self) -> None:
        """Draw the pause background in the center of the maze."""
        start_x = (self.maze.width - 5) // 2 * CELL_SIZE
        start_y = (self.maze.height - 5) // 2 * CELL_SIZE
        for y in range(5):
            for x in range(5):
                self.screen.blit(
                    self.fill_image,
                    (start_x + x * CELL_SIZE,
                     start_y + y * CELL_SIZE)
                )
