
"""Tests for the highscore table (src/highscores.py)."""

import json
from pathlib import Path

import pytest

from src.highscores import (
    MAX_ENTRIES,
    HighscoreEntry,
    HighscoreTable,
)


def write(tmp_path: Path, content: str) -> str:
    """Write content to a temporary highscore file and return its path.

    Args:
        tmp_path: Temporary directory given by pytest.
        content: Raw text to write in the file.

    Returns:
        The path of the file, as a string.
    """
    path = tmp_path / "scores.json"
    path.write_text(content, encoding="utf-8")
    return str(path)


def loaded(path: str) -> HighscoreTable:
    """Return a table loaded from path.

    Args:
        path: Highscore file to read.

    Returns:
        The loaded table.
    """
    table = HighscoreTable(path)
    table.load()
    return table


def full_table(tmp_path: Path) -> HighscoreTable:
    """Return a full table with scores 100, 200, ..., 1000.

    Args:
        tmp_path: Temporary directory given by pytest.

    Returns:
        A table with MAX_ENTRIES entries.
    """
    table = HighscoreTable(str(tmp_path / "scores.json"))
    for i in range(1, MAX_ENTRIES + 1):
        table.entries.append(HighscoreEntry(f"P{i}", i * 100))
    table.entries.sort(key=lambda e: e.score, reverse=True)
    return table


# ---------- names ----------

@pytest.mark.parametrize("name", ["Mickael", "Jana 42", "A", "abcdefghij"])
def test_valid_names(name: str) -> None:
    """Letters, digits and spaces, 1 to 10 characters, are accepted."""
    assert HighscoreTable.is_valid_name(name)


@pytest.mark.parametrize("name", ["", "   ", "abcdefghijk", "Mick@el",
                                  "a-b", "é"])
def test_invalid_names(name: str) -> None:
    """Empty, blank, too long or special names are refused."""
    assert not HighscoreTable.is_valid_name(name)


# ---------- load ----------

def test_missing_file_is_empty(
        tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """A missing file gives an empty table, without any warning."""
    table = loaded(str(tmp_path / "absent.json"))
    assert table.entries == []
    assert capsys.readouterr().err == ""


def test_broken_json_is_empty(
        tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """A corrupted file gives an empty table and a warning."""
    table = loaded(write(tmp_path, '[{"name": "A", "score": '))
    assert table.entries == []
    assert "Warning" in capsys.readouterr().err


def test_not_a_list_is_empty(
        tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Valid JSON that is not a list gives an empty table and a warning."""
    table = loaded(write(tmp_path, '{"name": "A", "score": 10}'))
    assert table.entries == []
    assert "Warning" in capsys.readouterr().err


def test_directory_instead_of_file(tmp_path: Path) -> None:
    """A directory path does not crash."""
    table = loaded(str(tmp_path))
    assert table.entries == []


def test_invalid_entries_are_skipped(tmp_path: Path) -> None:
    """Only well-formed entries are kept."""
    data = [
        {"name": "Good", "score": 500},
        {"name": "TooLongName1", "score": 900},
        {"name": "Bad!", "score": 800},
        {"name": "Neg", "score": -5},
        {"name": "Bool", "score": True},
        {"name": "Float", "score": 3.5},
        {"name": 42, "score": 100},
        {"score": 100},
        "not a dict",
    ]
    table = loaded(write(tmp_path, json.dumps(data)))
    assert table.entries == [HighscoreEntry("Good", 500)]


def test_load_sorts_and_keeps_ten(tmp_path: Path) -> None:
    """Twelve scores give the ten best, best first."""
    data = [{"name": f"P{i}", "score": i * 10} for i in range(12)]
    table = loaded(write(tmp_path, json.dumps(data)))
    scores = [e.score for e in table.entries]
    assert len(scores) == MAX_ENTRIES
    assert scores == sorted(scores, reverse=True)
    assert scores[0] == 110
    assert scores[-1] == 20


def test_load_twice_does_not_duplicate(tmp_path: Path) -> None:
    """Loading again replaces the entries instead of adding them."""
    table = loaded(write(tmp_path, '[{"name": "A", "score": 10}]'))
    table.load()
    assert len(table.entries) == 1

# ---------- is_highscore ----------


def test_zero_is_never_a_highscore(tmp_path: Path) -> None:
    """A score of 0 is not worth saving."""
    table = HighscoreTable(str(tmp_path / "scores.json"))
    assert not table.is_highscore(0)


def test_any_positive_score_enters_a_short_table(tmp_path: Path) -> None:
    """Below ten entries, every positive score enters."""
    table = HighscoreTable(str(tmp_path / "scores.json"))
    assert table.is_highscore(1)


def test_full_table_needs_better_than_last(tmp_path: Path) -> None:
    """A full table only accepts a score above its lowest one."""
    table = full_table(tmp_path)
    assert not table.is_highscore(50)
    assert not table.is_highscore(100)
    assert table.is_highscore(101)

# ---------- add ----------


def test_add_keeps_order(tmp_path: Path) -> None:
    """A new score is inserted at its rank."""
    table = HighscoreTable(str(tmp_path / "scores.json"))
    table.add("Low", 100)
    table.add("High", 300)
    table.add("Mid", 200)
    assert [e.name for e in table.entries] == ["High", "Mid", "Low"]


def test_add_to_full_table_drops_lowest(tmp_path: Path) -> None:
    """Adding to a full table removes the lowest score."""
    table = full_table(tmp_path)
    assert table.add("New", 550)
    assert len(table.entries) == MAX_ENTRIES
    assert HighscoreEntry("New", 550) in table.entries
    assert table.entries[-1].score == 200


def test_add_refuses_invalid_name(tmp_path: Path) -> None:
    """An invalid name is not added."""
    table = HighscoreTable(str(tmp_path / "scores.json"))
    assert not table.add("Bad!", 500)
    assert table.entries == []


def test_add_refuses_low_score(tmp_path: Path) -> None:
    """A score too low for a full table is not added."""
    table = full_table(tmp_path)
    assert not table.add("Low", 100)
    assert len(table.entries) == MAX_ENTRIES

# ---------- save ----------


def test_save_then_load_round_trip(tmp_path: Path) -> None:
    """Saved scores are read back identically."""
    path = str(tmp_path / "scores.json")
    table = HighscoreTable(path)
    table.add("Jana", 1500)
    table.add("Mickael", 1200)
    assert table.save()
    assert loaded(path).entries == table.entries


def test_save_creates_missing_directory(tmp_path: Path) -> None:
    """The parent directory is created if needed."""
    path = tmp_path / "data" / "leaderboard.json"
    table = HighscoreTable(str(path))
    table.add("A", 10)
    assert table.save()
    assert path.exists()


def test_save_failure_returns_false(
        tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Saving to a directory path fails cleanly, with a warning."""
    table = HighscoreTable(str(tmp_path))
    table.add("A", 10)
    assert not table.save()
    assert "Warning" in capsys.readouterr().err
