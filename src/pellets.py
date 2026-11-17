# pellets.py

from src.maze import Maze
from src.direction import Direction


class Pellets:
    def __init__(self, maze: Maze, start: tuple[int, int]) -> None:
        self.maze = maze

        self.regular: set[tuple[int, int]] = self.create_regular()
        self.super: set[tuple[int, int]] = self.create_super()

        # No regular pellets where super pellets or Pac-Man start
        # Python's built-in: set.difference_update()
        # difference() returns a new set, leaving the original unchanged
        # difference_update() modifies the existing set and returns None
        # discard() removes an element if present; 
        # it does not raise an error if the element is absent
        self.regular.difference_update(self.super)
        self.regular.discard(start)

    # place pellets in cells that have at least one direction
    # in which Pac-Man can move (not enclosed by walls)
    def create_regular(self) -> set[tuple[int, int]]:
        pellets = set()
        for y in range(self.maze.height):
            for x in range(self.maze.width):
                if any(
                    self.maze.can_move(x, y, direction)
                    for direction in Direction
                ):
                    pellets.add((x, y))
        return pellets

    def create_super(self) -> set[tuple[int, int]]:
        # Four target positions near the corners
        corners = [
            (0, 0),                                         # Top-left
            (self.maze.width - 1, 0),                       # Top-right
            (0, self.maze.height - 1),                      # Bottom-left
            (self.maze.width - 1, self.maze.height - 1),    # Bottom-right
        ]
        return set(corners)

    def collect(self, position: tuple[int, int]) -> str | None:
        if position in self.super:
            self.super.remove(position)
            return "super"
        if position in self.regular:
            self.regular.remove(position)
            return "regular"
        return None

    def is_empty(self) -> bool:
        # True if both sets are empty, False otherwise
        return not self.regular and not self.super