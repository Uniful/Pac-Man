"""The four directions, with their wall bit and their movement."""

from enum import IntEnum


class Direction(IntEnum):
    """A movement direction, with the bit used for its wall."""

    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8

    @property
    def delta(self) -> tuple[int, int]:
        """Return the (dx, dy) offset of this direction."""
        return _DELTA[self]

    @property
    def opposite(self) -> "Direction":
        """Return the opposite direction."""
        return _OPPOSITE[self]

    def next_cell(self, x: int, y: int) -> tuple[int, int]:
        """Return the cell reached from (x, y) in this direction.

        Args:
            x: Starting column.
            y: Starting row.

        Returns:
            The (x, y) of the next cell (it may be outside the maze).
        """
        dx, dy = self.delta
        return x + dx, y + dy


_DELTA: dict[Direction, tuple[int, int]] = {
    Direction.NORTH: (0, -1),
    Direction.SOUTH: (0, 1),
    Direction.EAST: (1, 0),
    Direction.WEST: (-1, 0),
}

_OPPOSITE: dict[Direction, Direction] = {
    Direction.NORTH: Direction.SOUTH,
    Direction.SOUTH: Direction.NORTH,
    Direction.EAST: Direction.WEST,
    Direction.WEST: Direction.EAST,
}
