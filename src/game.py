# game.py

import pygame
import time
import random

from src.config import Config
from src.direction import Direction
from src.maze import Maze
from src.renderer import Renderer
from src.player import Player
from src.pellets import Pellets


class Game:
    def __init__(self, config: Config) -> None:
        self.config: Config = config
        # Start with the first level
        self.level_index: int = 0
        level = self.config.level[self.level_index]
        self.remaining_time: float = float(self.config.level_max_time)

        # Maze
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
        self.move_interval: int = self.config.player_move_interval  # milliseconds
        self.move_timer: float = 0.0
        self.running: bool = True
        # self.clock: pygame.time.Clock = pygame.time.Clock()

    def check_pellets(self) -> bool:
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
        self.level_index += 1
        if self.level_index >= len(self.config.level):
            self.running = False
            # display a victory screen instead of closing the game  !! TO DO
            return
        self.start_level()

    def start_level(self) -> None:
        level = self.config.level[self.level_index]
        seed = random.randrange(2**32)
        # Generate the maze for this level
        self.maze = Maze(
            width=level.width,
            height=level.height,
            seed=seed,
        )
        # Reset Pac-Man's position
        self.start_x = self.maze.width // 2 - 1 + (self.maze.width % 2)
        self.start_y = self.maze.height // 2
        self.player.reset(self.start_x, self.start_y)
        # Generate new pellets
        self.pellets = Pellets(self.maze, (self.start_x, self.start_y))
        # Update the renderer for the new maze
        self.renderer = Renderer(self.maze)
        # Reset movement timing
        self.move_timer = 0.0
        # reset countdown for the new level
        self.remaining_time = float(self.config.level_max_time)
        # reset edible time power time
        self.power_time = 0.0

    # Run the game loop
    def run(self) -> None:
        previous_time = time.monotonic()  # measure elapsed time in seconds
        while self.running:
            current_time = time.monotonic()
            dt = (current_time - previous_time) * 1000  # to milliseconds
            previous_time = current_time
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
            if not self.running:
                break

            # draw the current state of the game
            self.renderer.screen.fill("black")
            self.renderer.draw_hud(score=self.score,
                                   level=self.level_index + 1,  # idx from 0
                                   lives=self.lives,
                                   t=self.remaining_time,)
            self.renderer.draw_maze()
            self.renderer.draw_pellets(self.pellets.regular,
                                       self.pellets.super)
            self.renderer.draw_player(self.player.x,
                                      self.player.y,
                                      self.player.direction)
            # self.renderer.draw_ghosts(self.ghosts)    # mickael

            # Display the newly rendered frame on the screen
            pygame.display.flip()
            time.sleep(1 / 60)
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

    def update(self, dt: float) -> None:

        # print(f"dt: {dt:.2f} ms")
        # print(f"Time before: {self.remaining_time:.2f} s")
        # self.remaining_time -= dt / 1000
        # print(f"Time after: {self.remaining_time:.2f} s")
        # if self.remaining_time <= 0:
        #     print("TIME OUT!")
        #     self.remaining_time = 0
        #     self.running = False
        #     return

        # Update level countdown (dt is in milliseconds)
        self.remaining_time -= dt / 1000
        if self.remaining_time <= 0:
            self.remaining_time = 0
            self.running = False  # temporary !!! later to handle timeout
            return

        # Update power mode countdown
        # max(0.0, ...) prevents the timer from becoming negative
        if self.power_time > 0:
            self.power_time = max(0.0, self.power_time - dt / 1000)

        # Update pacman movement
        self.move_timer += dt
        while self.move_timer >= self.move_interval:
            self.move_timer -= self.move_interval
            moved = self.player.move(self.maze)
            if moved and self.check_pellets():
                print("in update: level complete!")  # TO DELETE !!!
                self.next_level()
                return  # Level complete, exit update to start next level

    def check_collisions(self) -> None:
        for ghost in self.ghosts:
            if ghost.x == self.player.x and ghost.y == self.player.y:
                if self.power_time > 0:
                    print("eating ghost")
                    # Pac-Man eats the ghost
                else:
                    self.player_caught()

    def player_caught(self) -> None:
        self.lives -= 1
        self.power_time = 0.0
        if self.lives <= 0:
            self.running = False
            return
        self.player.reset(self.start_x, self.start_y)
        # for ghost in self.ghosts:
        #     ghost.reset()

    def activate_power_mode(self) -> None:
        self.power_time = float(self.config.edible_duration)
