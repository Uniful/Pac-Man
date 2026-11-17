"""Shortest distances in the maze, used by the ghosts."""

from collections import deque

from src.direction import Direction
from src.maze import Maze

Cell = tuple[int, int]


def distance_map(maze: Maze, target: Cell) -> dict[Cell, int]:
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
            if not maze.can_move(x, y, direction):
                continue
            new_cell = direction.next_cell(x, y)
            if new_cell not in distances:
                distances[new_cell] = distances[x, y] + 1
                queue.append(new_cell)
    return distances
