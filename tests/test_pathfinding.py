"""Tests for the distance map."""

from src.direction import Direction
from src.maze import Maze
from src.pathfinding import distance_map


def test_target_is_at_zero() -> None:
    """The target is at distance 0 from itself."""
    maze = Maze(15, 10, 42)
    assert distance_map(maze, (7, 5))[(7, 5)] == 0


def test_neighbours_are_one_step_more() -> None:
    """An open neighbour is never more than one step further."""
    maze = Maze(15, 10, 42)
    distances = distance_map(maze, (7, 5))
    for (x, y), dist in distances.items():
        for d in Direction:
            if maze.can_move(x, y, d):
                assert distances[d.next_cell(x, y)] <= dist + 1


def test_pattern_cells_are_unreachable() -> None:
    """Closed cells of the 42 pattern have no distance."""
    maze = Maze(15, 10, 42)
    distances = distance_map(maze, (7, 5))
    for y in range(maze.height):
        for x in range(maze.width):
            if maze.grid[y][x] == 15:
                assert (x, y) not in distances
