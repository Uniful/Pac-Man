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

generator = MazeGenerator(
    size=(10, 10),
    perfect=False,
    seed=42,
)

class Maze:
    # def __init__(self, config: MazeConfig) -> None:
    def __init__(self, width: int, height: int, seed: int = 42) -> None:
        """
        """
        self.generator = MazeGenerator(
            size=(self.width, self.height),
            perfect=False,  # False by default, here only to make it visible
            seed=seed,
        )
        self.grid: list[list[int]] = generator.maze  # Store the generated maze
        self.width: int = width  # n of columns
        self.height: int = heigth  # n of rows

        

    def has_wall(cell: int, wall: int) -> bool:
        """
        cell = 9  # North + West

        print(has_wall(cell, 1))  # True  (North)
        print(has_wall(cell, 2))  # False (East)
        print(has_wall(cell, 4))  # False (South)
        print(has_wall(cell, 8))  # True  (West)
        """
        return bool(cell & wall)
    
    def can_move(x: int, y: int, direction: str) -> bool:
        return bool

    # maze.has_wall(x, y, direction)
    # maze.can_move(x, y, direction)

    # Later to add Pac-Man-specific features 
    # such as starting positions, 
    # pacgums and ghost navigation.

maze = Maze(width=20, height=20, seed=42)
print(maze.grid)
if maze.has_wall(x=3, y=4, direction="north"):
    print("Movement blocked")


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




