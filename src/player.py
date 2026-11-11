# player.py

from src.direction import Direction
from src.maze import Maze


class Player:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        # Current movement direction
        self.direction: Direction | None = None
        # Direction requested by the keyboard
        self.next_direction: Direction | None = None

    def set_direction(self, direction: Direction) -> None:
        """
        Remember the direction requested by the player
        pressing the keyboard.
        """
        self.next_direction = direction

    def move(self, maze: Maze) -> bool:
        """
        move one cell in the given direction if possible.
        Prioritize the direction requested by the keyboard.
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

        if self.direction == Direction.NORTH:
            self.y -= 1
        elif self.direction == Direction.SOUTH:
            self.y += 1
        elif self.direction == Direction.EAST:
            self.x += 1
        elif self.direction == Direction.WEST:
            self.x -= 1
        return True

    def reset(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        self.direction = None
        self.next_direction = None
