# tests_maze.py

from src.maze import Maze
from src.direction import Direction


def test_maze_init() -> None:
    maze = Maze(width=20, height=20, seed=42)

    assert maze.width == 20
    assert maze.height == 20
    assert len(maze.grid) == 20
    assert len(maze.grid[0]) == 20

    print(maze.grid)
    if maze.has_wall(3, 4, Direction.NORTH):
        print("Movement blocked")


def test_has_wall() -> None:
    maze = Maze(width=10, height=10, seed=42)

    # Replace the generated grid with a simple known grid
    maze.grid = [
        [9, 1],
        [10, 6],
    ]

    assert maze.has_wall(0, 0, Direction.NORTH) is True
    assert maze.has_wall(0, 0, Direction.WEST) is True

    assert maze.has_wall(1, 1, Direction.EAST) is True
    assert maze.has_wall(1, 1, Direction.SOUTH) is True


def test_can_move() -> None:
    maze = Maze(width=10, height=10, seed=42)

    # Two horizontally adjacent cells with no wall between them
    maze.grid = [
        [9, 3],
        [12, 6],
    ]
    maze.width = len(maze.grid[0])
    maze.height = len(maze.grid)

    assert maze.can_move(0, 0, Direction.EAST) is True
    assert maze.can_move(1, 0, Direction.WEST) is True

    assert maze.can_move(0, 0, Direction.NORTH) is False
    assert maze.can_move(0, 0, Direction.WEST) is False
    assert maze.can_move(1, 0, Direction.EAST) is False


def main() -> None:
    test_maze_init()
    test_has_wall()
    test_can_move()
    print("All tests passed!")


if __name__ == "__main__":
    main()
