# maze.py

# 1. Generate a maze using the provided package.
# 2. Store the resulting grid.
# 3. Provide maze dimensions.
# 4. Answer questions about walls and possible movement.

from mazegenerator import MazeGenerator
from src.direction import Direction
from collections import deque

Cell = tuple[int, int]


class Maze:
    # def __init__(self, config: MazeConfig) -> None:
    def __init__(self, width: int, height: int, seed: int = 42) -> None:
        """
        """
        self.generator = MazeGenerator(
            size=(width, height),
            perfect=False,  # False by default, here only to make it visible
            seed=seed,
        )
        # Store the generated maze
        self.grid: list[list[int]] = self.generator.maze
        self.width: int = width  # n of columns
        self.height: int = height  # n of rows

    def distance_map(self, target: Cell) -> dict[Cell, int]:
        """Return, for every cell reachable from target, its distance to it.

        Args:
            maze: The maze to explore.
            target: The cell to measure distances to (usually the player)
        Returns:
            A dictionary {cell: number of steps to reach target}
        """
        distances: dict[Cell, int] = {target: 0}
        queue: deque[Cell] = deque([target])
        while queue:
            x, y = queue.popleft()
            for direction in Direction:
                if not self.can_move(x, y, direction):
                    continue
                new_cell = direction.next_cell(x, y)
                if new_cell not in distances:
                    distances[new_cell] = distances[x, y] + 1
                    queue.append(new_cell)
        return distances

    def has_wall(self, x: int, y: int, wall: Direction) -> bool:
        """
        cell = 9  # North + West
        x = column
        y = row
        wall = 8  # direction bitmask (1, 2, 4, or 8)
        ! should also handle coordinates outside the maze boundaries !
        Direction	Value (1111 - enclosed cell, value 15)
        North	1
        East	2
        South	4
        West	8
        1001 & 1000 = # 1000 (True, wall to the West)
        """
        # y is the first coordinate (row), x is the second (column)
        cell = self.grid[y][x]
        # binary AND operation cell & wall, 0010 & 0011 -> 2 (non-zero, True)
        return bool(cell & wall)

    def can_move(self, x: int, y: int, direction: Direction) -> bool:
        """
        maze.has_wall(0, 0, Direction.NORTH)
        """
        if not isinstance(direction, Direction):
            raise ValueError(f"Invalid direction: {direction}")
        # Check that the current cell is within bounds
        if not (0 <= x < self.width and 0 <= y < self.height):
            return False
        if self.has_wall(x, y, direction):
            return False
        # no wall in the direction, check if the next cell is within bounds
        y2 = y
        x2 = x
        if direction == Direction.NORTH:
            d2 = Direction.SOUTH
            y2 -= 1
        elif direction == Direction.SOUTH:
            d2 = Direction.NORTH
            y2 += 1
        elif direction == Direction.EAST:
            d2 = Direction.WEST
            x2 += 1
        else:  # direction == Direction.WEST:
            d2 = Direction.EAST
            x2 -= 1
        if not (0 <= x2 < self.width and 0 <= y2 < self.height):
            return False
        if not self.has_wall(x2, y2, d2):
            return True
        return False
