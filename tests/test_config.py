"""Tests for the config module (src/config.py)."""

import json
from pathlib import Path

from src.config import (
    DEFAULT_HEIGHT,
    DEFAULT_HIGHSCORE_FILENAME,
    DEFAULT_LIVES,
    DEFAULT_WIDTH,
    MAX_LIVES,
    MIN_LEVELS,
    MIN_LIVES,
    Config,
    ConfigLoader,
)


def load_text(tmp_path: Path, text: str) -> tuple[ConfigLoader, Config | None]:
    """Write text to a temporary config file and load it.

    Args:
        tmp_path: Temporary directory given by pytest.
        text: Content to write in the config file.

    Returns:
        The loader (to read its warnings) and the loaded Config.
    """
    path = tmp_path / "config.json"
    path.write_text(text, encoding="utf-8")
    loader = ConfigLoader(str(path))
    return loader, loader.load()


def load_dict(tmp_path: Path,
              data: object) -> tuple[ConfigLoader, Config | None]:
    """Write a Python object as JSON to a config file and load it.

    Args:
        tmp_path: Temporary directory given by pytest.
        data: Object to serialize as JSON.

    Returns:
        The loader and the loaded Config.
    """
    return load_text(tmp_path, json.dumps(data))


def valid_levels(count: int) -> list[dict[str, int]]:
    """Return a list of valid level dictionaries.

    Args:
        count: Number of levels to create.

    Returns:
        A list of levels with increasing widths.
    """
    return [{"width": 15 + i, "height": 12} for i in range(count)]


def full_config() -> dict[str, object]:
    """Return a complete config where no value equals its default.

    Returns:
        A valid config dictionary.
    """
    return {
        "highscore_filename": "scores_test.json",
        "lives": 7,
        "points_per_pacgum": 20,
        "points_per_super_pacgum": 80,
        "points_per_ghost": 300,
        "seed": 123,
        "level_max_time": 120,
        "level": valid_levels(MIN_LEVELS),
        "edible_duration": 10,
        "ghost_respawn_delay": 8,
        "player_move_interval": 120,
        "ghost_move_interval": 200,
    }


def has_warning(loader: ConfigLoader, text: str) -> bool:
    """Tell whether one of the loader warnings contains text.

    Args:
        loader: Loader that already ran load().
        text: Text to look for.

    Returns:
        True if a warning contains the text.
    """
    return any(text in w for w in loader.warnings)


# ---------- valid config ----------

def test_full_valid_config(tmp_path: Path) -> None:
    """Every value is read and no warning is emitted."""
    loader, config = load_dict(tmp_path, full_config())
    assert config is not None
    assert config.highscore_filename == "scores_test.json"
    assert config.lives == 7
    assert config.points_per_pacgum == 20
    assert config.points_per_super_pacgum == 80
    assert config.points_per_ghost == 300
    assert config.seed == 123
    assert config.level_max_time == 120
    assert len(config.level) == MIN_LEVELS
    assert config.level[0].width == 15
    assert loader.warnings == []
    assert config.edible_duration == 10
    assert config.ghost_respawn_delay == 8
    assert config.player_move_interval == 120
    assert config.ghost_move_interval == 200


# ---------- file and JSON errors ----------

def test_missing_file(tmp_path: Path) -> None:
    """A file that does not exist returns None."""
    loader = ConfigLoader(str(tmp_path / "absent.json"))
    assert loader.load() is None


def test_directory_instead_of_file(tmp_path: Path) -> None:
    """A directory path returns None."""
    loader = ConfigLoader(str(tmp_path))
    assert loader.load() is None


def test_empty_file(tmp_path: Path) -> None:
    """An empty file returns None."""
    _, config = load_text(tmp_path, "")
    assert config is None


def test_broken_json(tmp_path: Path) -> None:
    """A missing comma returns None."""
    _, config = load_text(tmp_path, '{\n "lives": 3\n "seed": 42\n}')
    assert config is None


def test_json_not_an_object(tmp_path: Path) -> None:
    """Valid JSON that is not an object returns None."""
    _, config = load_text(tmp_path, "[1, 2]")
    assert config is None


def test_only_comments(tmp_path: Path) -> None:
    """A file containing only comments returns None."""
    _, config = load_text(tmp_path, "# nothing\n# here\n")
    assert config is None


# ---------- comments ----------

def test_comments_are_ignored(tmp_path: Path) -> None:
    """Comment lines at start, middle and end are ignored."""
    text = (
        "# start comment\n"
        "{\n"
        '    "lives": 5,\n'
        "        # indented comment\n"
        '    "seed": 7\n'
        "}\n"
        "# end comment\n"
    )
    _, config = load_text(tmp_path, text)
    assert config is not None
    assert config.lives == 5
    assert config.seed == 7


def test_hash_inside_value_is_kept(tmp_path: Path) -> None:
    """A '#' inside a string value is not treated as a comment."""
    text = '{\n    "highscore_filename": "#scores.json"\n}'
    _, config = load_text(tmp_path, text)
    assert config is not None
    assert config.highscore_filename == "#scores.json"


# ---------- missing keys ----------

def test_empty_object_uses_defaults(tmp_path: Path) -> None:
    """An empty object gives every default and MIN_LEVELS levels."""
    loader, config = load_dict(tmp_path, {})
    assert config is not None
    assert config == Config(level=config.level)
    assert len(config.level) == MIN_LEVELS
    assert has_warning(loader, "lives: missing")


def test_unknown_key_is_ignored(tmp_path: Path) -> None:
    """An unknown key does not crash and does not change values."""
    data = full_config()
    data["unknown_key"] = 42
    _, config = load_dict(tmp_path, data)
    assert config is not None
    assert config.lives == 7


# ---------- integer values ----------

def test_lives_wrong_type_string(tmp_path: Path) -> None:
    """A string instead of an int gives the default."""
    loader, config = load_dict(tmp_path, {"lives": "three"})
    assert config is not None
    assert config.lives == DEFAULT_LIVES
    assert has_warning(loader, "lives: expected int")


def test_lives_bool_is_rejected(tmp_path: Path) -> None:
    """true is not accepted as an int."""
    loader, config = load_dict(tmp_path, {"lives": True})
    assert config is not None
    assert config.lives == DEFAULT_LIVES
    assert has_warning(loader, "lives: expected int")


def test_lives_float_is_rejected(tmp_path: Path) -> None:
    """A float is not accepted as an int."""
    _, config = load_dict(tmp_path, {"lives": 3.5})
    assert config is not None
    assert config.lives == DEFAULT_LIVES


def test_lives_list_is_rejected(tmp_path: Path) -> None:
    """A list is not accepted as an int."""
    _, config = load_dict(tmp_path, {"lives": [3]})
    assert config is not None
    assert config.lives == DEFAULT_LIVES


def test_lives_null_is_rejected(tmp_path: Path) -> None:
    """null is not accepted as an int."""
    _, config = load_dict(tmp_path, {"lives": None})
    assert config is not None
    assert config.lives == DEFAULT_LIVES


def test_lives_bounds_are_accepted(tmp_path: Path) -> None:
    """The exact min and max values are accepted without warning."""
    for value in (MIN_LIVES, MAX_LIVES):
        loader, config = load_dict(tmp_path, {"lives": value})
        assert config is not None
        assert config.lives == value
        assert not has_warning(loader, "lives:")


def test_lives_below_min(tmp_path: Path) -> None:
    """A value below the min gives the default."""
    loader, config = load_dict(tmp_path, {"lives": MIN_LIVES - 1})
    assert config is not None
    assert config.lives == DEFAULT_LIVES
    assert has_warning(loader, "out of range")


def test_lives_above_max(tmp_path: Path) -> None:
    """A value above the max gives the default."""
    loader, config = load_dict(tmp_path, {"lives": MAX_LIVES + 1})
    assert config is not None
    assert config.lives == DEFAULT_LIVES
    assert has_warning(loader, "out of range")


def test_negative_points(tmp_path: Path) -> None:
    """Negative points give the default."""
    _, config = load_dict(tmp_path, {"points_per_pacgum": -10})
    assert config is not None
    assert config.points_per_pacgum == 10


# ---------- string values ----------

def test_highscore_filename_empty(tmp_path: Path) -> None:
    """An empty filename gives the default."""
    _, config = load_dict(tmp_path, {"highscore_filename": "   "})
    assert config is not None
    assert config.highscore_filename == DEFAULT_HIGHSCORE_FILENAME


def test_highscore_filename_wrong_type(tmp_path: Path) -> None:
    """A number instead of a filename gives the default."""
    _, config = load_dict(tmp_path, {"highscore_filename": 42})
    assert config is not None
    assert config.highscore_filename == DEFAULT_HIGHSCORE_FILENAME


# ---------- levels ----------

def test_level_not_a_list(tmp_path: Path) -> None:
    """A level value that is not a list gives MIN_LEVELS default levels."""
    loader, config = load_dict(tmp_path, {"level": 5})
    assert config is not None
    assert len(config.level) == MIN_LEVELS
    assert has_warning(loader, "must be a list")


def test_level_item_not_an_object(tmp_path: Path) -> None:
    """An item that is not an object is ignored."""
    loader, config = load_dict(tmp_path, {"level": [42]})
    assert config is not None
    assert len(config.level) == MIN_LEVELS
    assert has_warning(loader, "[0]: expected an object")


def test_level_too_few_are_completed(tmp_path: Path) -> None:
    """Three valid levels are kept first, then completed."""
    _, config = load_dict(tmp_path, {"level": valid_levels(3)})
    assert config is not None
    assert len(config.level) == MIN_LEVELS
    assert [lv.width for lv in config.level[:3]] == [15, 16, 17]
    assert config.level[3].width == DEFAULT_WIDTH


def test_level_more_than_min_are_kept(tmp_path: Path) -> None:
    """More than MIN_LEVELS valid levels are all kept."""
    _, config = load_dict(tmp_path, {"level": valid_levels(12)})
    assert config is not None
    assert len(config.level) == 12


def test_level_invalid_size_uses_default(tmp_path: Path) -> None:
    """An out of range height is replaced by the default height."""
    levels = valid_levels(MIN_LEVELS)
    levels[0]["height"] = 500
    loader, config = load_dict(tmp_path, {"level": levels})
    assert config is not None
    assert config.level[0].height == DEFAULT_HEIGHT
    assert config.level[0].width == 15
    assert has_warning(loader, "height: 500 is out of range")
