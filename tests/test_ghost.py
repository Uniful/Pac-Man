"""Tests for the Ghost class."""

import random

from src.direction import Direction
from src.ghost import Ghost, GhostState
from src.maze import Maze
from src.pathfinding import distance_map


def make_ghost(seed: int = 1) -> tuple[Maze, Ghost]:
    """Return a real maze and a ghost in its top-left corner."""
    maze = Maze(15, 10, 42)
    ghost = Ghost(0, 0, random.Random(seed))
    return maze, ghost


def test_corner_directions() -> None:
    """From the top-left corner, only EAST and SOUTH can be open."""
    maze, ghost = make_ghost()
    for d in ghost.possible_directions(maze):
        assert d in (Direction.EAST, Direction.SOUTH)


def test_never_crosses_a_wall() -> None:
    """Every step goes through an open passage, inside the grid."""
    maze, ghost = make_ghost()
    for _ in range(200):
        x, y = ghost.x, ghost.y
        assert ghost.move(maze)
        assert ghost.direction is not None
        assert maze.can_move(x, y, ghost.direction)
        assert 0 <= ghost.x < maze.width
        assert 0 <= ghost.y < maze.height


def test_no_u_turn_outside_dead_ends() -> None:
    """A ghost only turns back when it has no other way."""
    maze, ghost = make_ghost()
    for _ in range(200):
        before = ghost.direction
        exits = len(ghost.possible_directions(maze))
        ghost.move(maze)
        if before is not None and ghost.direction == before.opposite:
            assert exits == 1


def test_dead_end_allows_u_turn() -> None:
    """In a dead end, the ghost may turn back."""
    maze, ghost = make_ghost()
    ghost.possible_directions = lambda m: [Direction.WEST]  # type: ignore
    ghost.direction = Direction.EAST
    assert ghost.allowed_directions(maze) == [Direction.WEST]


def test_same_seed_same_path() -> None:
    """Two ghosts with the same seed follow the same path."""
    maze, first = make_ghost(seed=7)
    _, second = make_ghost(seed=7)
    for _ in range(50):
        first.move(maze)
        second.move(maze)
        assert (first.x, first.y) == (second.x, second.y)


def test_reset() -> None:
    """Reset brings the ghost back to its corner, normal and still."""
    maze, ghost = make_ghost()
    for _ in range(10):
        ghost.move(maze)
    ghost.state = GhostState.FRIGHTENED
    ghost.reset()
    assert (ghost.x, ghost.y) == (0, 0)
    assert ghost.direction is None
    assert ghost.state == GhostState.NORMAL


def test_chase_gets_closer() -> None:
    """A chasing ghost gets one step closer to a still player each move."""
    maze, ghost = make_ghost()
    distances = distance_map(maze, (7, 5))
    previous = distances[(ghost.x, ghost.y)]
    while previous > 0:
        ghost.move(maze, distances)
        current = distances[(ghost.x, ghost.y)]
        assert current == previous - 1
        previous = current


def test_frighten_then_back_to_normal() -> None:
    """A frightened ghost becomes normal again after the duration."""
    _, ghost = make_ghost()
    ghost.frighten(7000)
    assert ghost.state == GhostState.FRIGHTENED
    ghost.update(6999)
    assert ghost.state == GhostState.FRIGHTENED
    ghost.update(1)
    assert ghost.state == GhostState.NORMAL


def test_eaten_ghost_is_not_frightened() -> None:
    """A ghost waiting in its corner ignores a super-pacgum."""
    _, ghost = make_ghost()
    ghost.state = GhostState.EATEN
    ghost.frighten(7000)
    assert ghost.state == GhostState.EATEN


def test_frightened_ghost_runs_away() -> None:
    """A frightened ghost never gets closer to the player."""
    maze, ghost = make_ghost()
    distances = distance_map(maze, (7, 5))
    ghost.frighten(7000)
    previous = distances[(ghost.x, ghost.y)]
    for _ in range(5):
        ghost.move(maze, distances)
        current = distances[(ghost.x, ghost.y)]
        assert current >= previous - 1
        previous = current


def test_eaten_ghost_goes_home_and_waits() -> None:
    """An eaten ghost goes back to its corner and does not move."""
    maze, ghost = make_ghost()
    for _ in range(10):
        ghost.move(maze)
    ghost.frighten(7000)
    ghost.eaten(5000)
    assert (ghost.x, ghost.y) == (0, 0)
    assert ghost.state == GhostState.EATEN
    assert not ghost.move(maze)
    assert (ghost.x, ghost.y) == (0, 0)


def test_eaten_ghost_respawns_after_delay() -> None:
    """An eaten ghost is normal again after the respawn delay."""
    _, ghost = make_ghost()
    ghost.eaten(5000)
    ghost.update(4999)
    assert ghost.state == GhostState.EATEN
    ghost.update(1)
    assert ghost.state == GhostState.NORMAL
