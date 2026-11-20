"""Cheat mode: switches that help the peer reviewer test the game."""

from dataclasses import dataclass


@dataclass
class Cheats:
    """State of the cheat switches (all off at start)."""
    invincible: bool = False
    frozen: bool = False
    fast: bool = False

    def toggle_invincible(self) -> None:
        """Turn invincibility on or off."""
        self.invincible = not self.invincible

    def toggle_frozen(self) -> None:
        """Freeze or unfreeze the ghosts."""
        self.frozen = not self.frozen

    def toggle_fast(self) -> None:
        """Turn double speed on or off."""
        self.fast = not self.fast

    def player_interval(self, base_ms: int) -> int:
        """Return the player move interval, halved when fast is on.

        Args:
            base_ms: Interval from the config (player_move_interval).

        Returns:
            The interval to use, at least 1 ms.
        """
        if self.fast:
            return max(1, base_ms // 2)
        return base_ms

    def labels(self) -> list[str]:
        """Return the names of the active switches, for the HUD."""
        result: list[str] = []
        if self.invincible:
            result.append("INVINCIBLE")
        if self.frozen:
            result.append("FROZEN")
        if self.fast:
            result.append("FAST")
        return result
