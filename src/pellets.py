"""Pacgums and super-pacgums of one level."""

from src.maze import Maze
from src.direction import Direction


class Pellets:
    """Regular and super-pacgums still on the board."""
    def __init__(self, maze: Maze, start: tuple[int, int]) -> None:
        """Place pacgums on every open cell and super pacgums in corners.

        Args:
            maze: The maze of the current level.
            start: Pac-man's start cell, left without a pacgum.
        """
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
        """Return every cell Pac-Man can leave (not enclosed by walls).

        Returns:
            The cells that get a regular pacgum.
        """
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
        """Return the four corner cells, which get a super pacgum.

        Returns:
            The cells that get a super pacgum.
        """
        corners = [
            (0, 0),                                         # Top-left
            (self.maze.width - 1, 0),                       # Top-right
            (0, self.maze.height - 1),                      # Bottom-left
            (self.maze.width - 1, self.maze.height - 1),    # Bottom-right
        ]
        return set(corners)

    def collect(self, position: tuple[int, int]) -> str | None:
        """Remove the pacgum on position, if there is one.

        Args:
            position: Cell where Pac-Man stands.

        Returns:
            "super", "regular", or None if the cell was empty.
        """
        if position in self.super:
            self.super.remove(position)
            return "super"
        if position in self.regular:
            self.regular.remove(position)
            return "regular"
        return None

    def is_empty(self) -> bool:
        """Return True when no pacgum is left."""
        return not self.regular and not self.super
