# mazy.py

# 1. Generate a maze using the provided package.
# 2. Store the resulting grid.
# 3. Provide maze dimensions.
# 4. Answer questions about walls and possible movement.

# MazeGenerator(
#     size=(15, 15),
#     perfect=False,
#     entry_cell=(0,0),
#     exit_cell=(-1, -1),
#     seed=0,
# )

from mazegenerator import MazeGenerator
from src.direction import Direction

# generator = MazeGenerator(
#     size=(10, 10),
#     perfect=False,
#     seed=42,
# )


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

# Later to add Pac-Man-specific features
# such as starting positions,
# pacgums and ghost navigation.

# From Mickael the interface configuration field names:
# config = load_config("config.json")
# maze = Maze(
#     width=config.maze_width,
#     height=config.maze_height,
#     seed=config.seed,
# )
# or
# maze = Maze(
#     width=config.levels[0].width,
#     height=config.levels[0].height,
#     seed=config.seed,
# )
