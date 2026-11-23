"""Pac-Man: position and movement driven by the keyboard."""

from src.direction import Direction
from src.maze import Maze


class Player:
    """Pac-Man, moving one cell at a time in the maze."""

    def __init__(self, x: int, y: int) -> None:
        """Place Pac-Man on its start cell, not moving yet.

        Args:
            x: Start column.
            y: Start row.
        """
        self.x = x
        self.y = y
        # Current movement direction
        self.direction: Direction | None = None
        # Direction requested by the keyboard
        self.next_direction: Direction | None = None

    def set_direction(self, direction: Direction) -> None:
        """Remember the direction requested with the keyboard.

        It is applied at the next move, as soon as there is no wall.

        Args:
            direction: Direction of the pressed arrow key.
        """
        self.next_direction = direction

    def move(self, maze: Maze) -> bool:
        """Move one cell, trying the requested direction first.

        If the requested direction is blocked, Pac-Man keeps going in
        its current direction until a wall stops it.

        Args:
            maze: The maze Pac-Man moves in.

        Returns:
            True if Pac-Man moved.
        """
        # First, try the requested direction
        if self.next_direction is not None:
            if maze.can_move(self.x, self.y, self.next_direction):
                self.direction = self.next_direction
                self.next_direction = None
        # No direction selected yet
        if self.direction is None:
            return False
        # Check whether movement is possible
        if not maze.can_move(self.x, self.y, self.direction):
            return False
        self.x, self.y = self.direction.next_cell(self.x, self.y)
        return True

    def reset(self, x: int, y: int) -> None:
        """Put Pac-Man back on a cell, stopped.

        Args:
            x: Column to restart from.
            y: Row to restart from.
        """
        self.x = x
        self.y = y
        self.direction = None
        self.next_direction = None
