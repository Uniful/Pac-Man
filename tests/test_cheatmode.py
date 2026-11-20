"""Tests for the cheat switches (src/cheats.py)."""

from src.cheats import Cheats


def test_all_off_at_start() -> None:
    """A new Cheats has every switch off and no label."""
    cheats = Cheats()
    assert not cheats.invincible
    assert not cheats.frozen
    assert not cheats.fast
    assert cheats.labels() == []


def test_toggle_twice_comes_back() -> None:
    """Each toggle turns its switch on, then off again."""
    cheats = Cheats()
    cheats.toggle_invincible()
    cheats.toggle_frozen()
    cheats.toggle_fast()
    assert cheats.invincible and cheats.frozen and cheats.fast
    cheats.toggle_invincible()
    cheats.toggle_frozen()
    cheats.toggle_fast()
    assert not (cheats.invincible or cheats.frozen or cheats.fast)


def test_toggles_are_independent() -> None:
    """Toggling one switch does not change the others."""
    cheats = Cheats()
    cheats.toggle_frozen()
    assert cheats.frozen
    assert not cheats.invincible
    assert not cheats.fast


def test_labels_follow_switches() -> None:
    """Labels list the active switches, in a fixed order."""
    cheats = Cheats()
    cheats.toggle_fast()
    assert cheats.labels() == ["FAST"]
    cheats.toggle_invincible()
    assert cheats.labels() == ["INVINCIBLE", "FAST"]


def test_player_interval_normal() -> None:
    """Without fast, the interval is unchanged."""
    assert Cheats().player_interval(200) == 200


def test_player_interval_fast() -> None:
    """With fast, the interval is halved."""
    cheats = Cheats()
    cheats.toggle_fast()
    assert cheats.player_interval(200) == 100


def test_player_interval_never_zero() -> None:
    """A tiny interval never becomes 0 (no infinite loop)."""
    cheats = Cheats()
    cheats.toggle_fast()
    assert cheats.player_interval(1) == 1
