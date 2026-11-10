# renderer.py
# The renderer reads the objects' positions but does not modify them.

"""
1. Open a Pygame window.
2. Calculate cell dimensions.
3. Draw the walls using maze.has_wall().
4. Update the display.
5. Draw the player possition to the renderer.
6. Add keyboard event handling to continuously move the player.
7. Draw the ghosts and pellets.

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
from src.maze import Maze

# pygame.init()

CELL_SIZE = 32
# screen = pygame.display.set_mode((640, 480))
# pygame.display.set_caption("Pac-Man")

# clock = pygame.time.Clock()
# running = True

# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False

#     # fill the screen with a color to wipe away anything from last frame
#     screen.fill("black")

#     # Draw a wall
#     pygame.draw.rect(screen, "blue", (64, 64, 32, 32))

#     # Draw Pac-Man
#     # pygame.draw.circle(screen, "red", player_pos, 40)
#     pygame.draw.circle(screen, "yellow", (160, 160), 14)

#     # Draw a pellet
#     pygame.draw.circle(screen, "white", (240, 160), 3)

#     # display your work on screen
#     pygame.display.flip()
#     clock.tick(60)  # limits FPS to 60

# pygame.quit()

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


    # def draw_player(self, player):
    #     ...

    # def draw_ghosts(self, ghosts):
    #     ...

    # def draw_score(self, score: int):
    #     ...

    # def render(self, game):
    #     ...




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


    # let game.py owen the main loop and keyboard event handling,
    # while renderer.py concentrates on drawing.
    # That avoids having several independent loops