"""Ghosts: their state and how they move in the maze."""


import random
from enum import Enum

from src.direction import Direction
from src.maze import Maze, Cell

FAR = 10**9
WANDER_CHANCE = (0.0, 0.2, 0.4, 0.6)


class GhostState(Enum):
    """What a ghost is currently doing."""

    NORMAL = "normal"
    FRIGHTENED = "frightened"
    EATEN = "eaten"


class Ghost:
    """A ghost that moves one cell at a time in the maze."""

    def __init__(self, x: int, y: int, rng: random.Random,
                 index: int = 0) -> None:
        """Place the ghost on its start cell.

        Args:
            x: Start column (a corner of the maze).
            y: Start row.
            rng: Random generator shared by the game.
            index: Ghost number (0 to 3), used for its sprite and behavior.
        """
        self.start_x = x
        self.start_y = y
        self.x = x
        self.y = y
        self.rng = rng
        self.index = index
        self.direction: Direction | None = None
        self.state = GhostState.NORMAL
        self.state_timer = 0.0

    def possible_directions(self, maze: Maze) -> list[Direction]:
        """Return every direction open from the current cell.

        Args:
            maze: The maze the ghost moves in.

        Returns:
            The directions without a wall.
        """
        return [d for d in Direction if maze.can_move(self.x, self.y, d)]

    def allowed_directions(self, maze: Maze) -> list[Direction]:
        """Return the open directions without the U-turn, if possible.

        Args:
            maze: The maze the ghost moves in.

        Returns:
            The open directions; the U-turn is kept only in a dead end.
        """
        possible = self.possible_directions(maze)
        if self.direction is None:
            return possible
        back = self.direction.opposite
        allowed = [d for d in possible if d != back]
        if not allowed:
            return possible
        return allowed

    def move(self,
             maze: Maze,
             distances: dict[Cell, int] | None = None
             ) -> bool:
        """Move one cell, chasing the player or wandering.

        Args:
            maze: The maze the ghost moves in.
            distances: Distance map to the player; None to always wander.

        Returns:
            True if the ghost moved.
        """
        if self.state == GhostState.EATEN:
            return False
        chance = WANDER_CHANCE[self.index % len(WANDER_CHANCE)]
        chasing = (distances is not None
                   and self.rng.random() >= chance)
        if self.state == GhostState.FRIGHTENED and distances is not None:
            direction = self.flee_direction(maze, distances)
        elif chasing and distances is not None:
            direction = self.chase_direction(maze, distances)
        else:
            options = self.allowed_directions(maze)
            direction = self.rng.choice(options) if options else None
        if direction is None:
            return False
        self.direction = direction
        self.x, self.y = self.direction.next_cell(self.x, self.y)
        return True

    def reset(self) -> None:
        """Send the ghost back to its start cell, in the normal state."""
        self.x = self.start_x
        self.y = self.start_y
        self.direction = None
        self.state = GhostState.NORMAL
        self.state_timer = 0.0

    def chase_direction(self,
                        maze: Maze,
                        distances: dict[Cell, int]
                        ) -> Direction | None:
        """Return the allowed direction that gets closest to the player."""
        options = self.allowed_directions(maze)
        if not options:
            return None
        return min(options, key=lambda d: distances.get(
                       d.next_cell(self.x, self.y), FAR))

    def flee_direction(self,
                       maze: Maze,
                       distances: dict[Cell, int]
                       ) -> Direction | None:
        """Return the allowed direction that gets furthest from the player."""
        options = self.allowed_directions(maze)
        if not options:
            return None
        return max(options, key=lambda d: distances.get(
            d.next_cell(self.x, self.y), -1))

    def frighten(self, duration_ms: int) -> None:
        """Make the ghost edible for duration_ms milliseconds.

        Args:
            duration_ms: How long the ghost stays frightened.
        """
        if self.state == GhostState.EATEN:
            return
        self.state = GhostState.FRIGHTENED
        self.state_timer = duration_ms
        if self.direction is not None:
            self.direction = self.direction.opposite

    def update(self, dt: float) -> None:
        """Let time pass for the state timer.

        Args:
            dt: Time elapsed since the last frame, in milliseconds.
        """
        if self.state == GhostState.NORMAL:
            return
        self.state_timer -= dt
        if self.state_timer <= 0:
            self.state = GhostState.NORMAL
            self.state_timer = 0.0

    def eaten(self, delay_ms: int) -> None:
        """Send the ghost home, where it waits before coming back.

        Args:
            delay_ms: How long the ghost waits in its corner.
        """
        self.x, self.y = self.start_x, self.start_y
        self.direction = None
        self.state = GhostState.EATEN
        self.state_timer = delay_ms
