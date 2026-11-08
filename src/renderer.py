# renderer.py

"""
1. Open a Pygame window.
2. Calculate cell dimensions.
3. Draw the walls using maze.has_wall().
4. Update the display.
No player, ghosts or pellets yet.
For the first version, I recommend cell-by-cell movement,
not smooth pixel movement.

For example, pressing → moves Pac-Man from (3, 5) to (4, 5),
provided there is no wall.

This matches your existing maze.can_move() implementation
and will be much easier to test.

Later, you can add smooth animation in the renderer without
changing the fundamental maze logic.
"""


import pygame
from src.direction import Direction

class Renderer:
    def __init__(self, maze: Maze) -> None:
        ...

    def draw_maze(self) -> None:
        maze.has_wall(x, y, Direction.NORTH)
        maze.has_wall(x, y, Direction.EAST)
        maze.has_wall(x, y, Direction.SOUTH)
        maze.has_wall(x, y, Direction.WEST)
        pygame.draw.line()

    # def get_direction(event: pygame.event.Event) -> Direction | None:
    #     if event.type != pygame.KEYDOWN:
    #         return None

    #     if event.key in (pygame.K_UP, pygame.K_w):
    #         return Direction.NORTH

    #     if event.key in (pygame.K_DOWN, pygame.K_s):
    #         return Direction.SOUTH

    #     if event.key in (pygame.K_LEFT, pygame.K_a):
    #         return Direction.WEST

    #     if event.key in (pygame.K_RIGHT, pygame.K_d):
    #         return Direction.EAST

    #     return None