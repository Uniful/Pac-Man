# renderer.py

"""
Renderer reads the objects' positions but does not modify them.

1. Open a Pygame window.
2. Calculate cell dimensions.
3. Draw the walls using maze.has_wall().
4. Update the display.
5. Draw the player possition .
6. Add keyboard event handling to continuously move the player.
7. Draw the ghosts and pellets.

For this first version:
cell-by-cell movement, not smooth pixel movement.

For example, pressing → moves Pac-Man from (3, 5) to (4, 5),
provided there is no wall.

Smooth animation can be added later if needed.
"""

import pygame
from src.direction import Direction
from src.maze import Maze
from src.player import Player

CELL_SIZE = 32
HUD_HEIGHT = 40


class Renderer:
    def __init__(self, maze: Maze) -> None:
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
        
        self.font = pygame.font.Font(None, 28)

    # a wall shared by two adjacent cells will be drawn twice
    def draw_maze(self) -> None:
        for y in range(self.maze.height):
            for x in range(self.maze.width):
                walls = self.maze.grid[y][x]
                self.screen.blit(
                    self.wall_images[walls],
                    (x * CELL_SIZE, y * CELL_SIZE)
                )

    def draw_player(self, x: int, y: int, direction: Direction | None) -> None:
        if direction is None:
            direction = Direction.NORTH  # default direction if none provided
        image = self.pacman_images[direction]

        self.screen.blit(image, (x * CELL_SIZE, y * CELL_SIZE))

    def draw_pellets(self, pellets: set[tuple[int, int]]) -> None:
        image = pygame.image.load("assets/pellet.png").convert_alpha()
        for x, y in pellets:
            self.screen.blit(image, (x * CELL_SIZE, y * CELL_SIZE))

    # def draw_ghosts(self, ghosts):        # mickael
    #     ...

    def draw_hud(self, score: int, level: int, lives: int) -> None:
        text = f"SCORE: {score}    LEVEL: {level}    LIVES: {lives}"
        surface = self.font.render(text, True, "white")
        y = self.maze.height * CELL_SIZE + 8
        self.screen.blit(surface, (10, y))

    # def render(self, game):
    #     ...
