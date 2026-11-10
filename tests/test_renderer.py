# test_renderer.py

import pytest
import pygame
from src.renderer import Renderer
from src.maze import Maze


def main():
    pygame.init()

    maze = Maze(width=15, height=15)
    renderer = Renderer(maze)

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        renderer.screen.fill("black")                                                   
        renderer.draw_maze()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()