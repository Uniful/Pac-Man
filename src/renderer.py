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


class Renderer:
    def __init__(self, maze: Maze) -> None:
        self.maze = maze
        self.screen = pygame.display.set_mode((
            maze.width * CELL_SIZE,
            maze.height * CELL_SIZE
        ))
        pygame.display.set_caption("Pac-Man")

    # a wall shared by two adjacent cells will be drawn twice
    def draw_maze(self) -> None:
        for y in range(self.maze.height):
            for x in range(self.maze.width):
                px = x * CELL_SIZE
                py = y * CELL_SIZE
                if self.maze.has_wall(x, y, Direction.NORTH):
                    pygame.draw.line(self.screen, "blue", (px, py), (px + CELL_SIZE, py), 2)
                if self.maze.has_wall(x, y, Direction.EAST):
                    pygame.draw.line(self.screen, "blue", (px + CELL_SIZE, py), (px + CELL_SIZE, py + CELL_SIZE), 2)
                if self.maze.has_wall(x, y, Direction.SOUTH):
                    pygame.draw.line(self.screen, "blue", (px, py + CELL_SIZE), (px + CELL_SIZE, py + CELL_SIZE), 2)
                if self.maze.has_wall(x, y, Direction.WEST):
                    pygame.draw.line(self.screen, "blue", (px, py), (px, py + CELL_SIZE), 2)

    def draw_player(self, x: int, y: int) -> None:
        center_x = x * CELL_SIZE + CELL_SIZE // 2
        center_y = y * CELL_SIZE + CELL_SIZE // 2

        pygame.draw.circle(
            self.screen,
            "yellow",
            (center_x, center_y),
            CELL_SIZE // 3,
        )

    def draw_pellets(self, pellets: set[tuple[int, int]]) -> None:
        for x, y in pellets:
            center_x = x * CELL_SIZE + CELL_SIZE // 2
            center_y = y * CELL_SIZE + CELL_SIZE // 2

            pygame.draw.circle(
                self.screen,
                "white",
                (center_x, center_y),
                3,
            )

    # def draw_ghosts(self, ghosts):        # mickael
    #     ...

    # def draw_score(self, score: int):
    #     ...

    # def render(self, game):
    #     ...
