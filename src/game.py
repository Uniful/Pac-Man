# game.py

import pygame

from src.config import Config
from src.direction import Direction
from src.maze import Maze
from src.renderer import Renderer
from src.player import Player


class Game:
    def __init__(self, config: Config) -> None:
        self.config = config
        # Start with the first level
        self.level_index = 0
        level = self.config.level[self.level_index]

        # Maze
        self.maze = Maze(
            width=level.width,
            height=level.height,
            seed=self.config.seed,
        )

        # Player, starts at the middle bottom of the maze
        start_x = self.maze.width // 2
        start_y = self.maze.height - 2
        self.player = Player(start_x, start_y)
        self.lives = self.config.lives

        # Ghosts into corners                                           # mickael

        # Pellets into all empty cells (excluding enclosed cells)       # jana

        # Initialize pygame and the renderer
        pygame.init()
        self.renderer = Renderer(self.maze)
        self.move_interval = 150
        self.move_timer = 0
        self.running = True
        self.clock = pygame.time.Clock()

    # Run the game loop
    def run(self) -> None:
        while self.running:
            # Limit the frame rate to 60 FPS
            # Time elapsed since previous frame
            dt = self.clock.tick(60)
            # Process keyboard and window events:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    direction = self.get_direction(event.key)
                    if direction is not None:
                        self.player.set_direction(direction)
            if not self.running:
                break
            self.update(dt)

            # draw the current state of the game
            self.renderer.screen.fill("black")
            self.renderer.draw_maze()
            self.renderer.draw_player(self.player.x, self.player.y)
            # self.renderer.draw_pellets(self.pellets)  # jana
            # self.renderer.draw_ghosts(self.ghosts)    # mickael

            # Display the newly rendered frame on the screen
            pygame.display.flip()
        pygame.quit()

    def get_direction(self, key: int) -> Direction | None:
        if key == pygame.K_UP:
            return Direction.NORTH
        if key == pygame.K_DOWN:
            return Direction.SOUTH
        if key == pygame.K_LEFT:
            return Direction.WEST
        if key == pygame.K_RIGHT:
            return Direction.EAST
        return None

    def update(self, dt: int) -> None:
        self.move_timer += dt
        while self.move_timer >= self.move_interval:
            self.player.move(self.maze)
            self.move_timer -= self.move_interval
