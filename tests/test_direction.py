from src.direction import Direction


def test_next_cell() -> None:
    """Each direction moves one cell the right way."""
    assert Direction.NORTH.next_cell(5, 5) == (5, 4)
    assert Direction.SOUTH.next_cell(5, 5) == (5, 6)
    assert Direction.EAST.next_cell(5, 5) == (6, 5)
    assert Direction.WEST.next_cell(5, 5) == (4, 5)


def test_opposite_twice_is_identity() -> None:
    """The opposite of the opposite is the direction itself."""
    for d in Direction:
        assert d.opposite.opposite == d


def test_opposite_moves_back() -> None:
    """Moving then moving in the opposite direction returns to start."""
    for d in Direction:
        x, y = d.next_cell(5, 5)
        assert d.opposite.next_cell(x, y) == (5, 5)
