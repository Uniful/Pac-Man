"""Highscores: the 10 best scores, saved in a JSON file."""

import json
import os
import sys
import re
from dataclasses import dataclass

MAX_ENTRIES = 10
MAX_NAME_LENGTH = 10


@dataclass
class HighscoreEntry:
    """One line of the highscore table."""
    name: str
    score: int


class HighscoreTable:
    """Load, update and save th best scores."""

    def __init__(self, path: str) -> None:
        """Remember the file path; the table starts empty.

        Args:
            path: Highscore file, from the config (highscore_filename)
        """
        self.path = path
        self.entries: list[HighscoreEntry] = []

    @staticmethod
    def is_valid_name(name: str) -> bool:
        """Return True if name has 1 to 10 letters, digits or spaces.

        Args:
            name: Name typed by the player.

        Returns:
            True if the name can be saved.
        """
        if not name.strip():
            return False
        check = r"[a-zA-Z0-9 ]{1,10}"
        return bool(re.fullmatch(check, name))

    def load(self) -> None:
        """Read the file and keep only the valid entries, best first."""
        self.entries = []
        try:
            with open(self.path, "r", encoding="utf-8") as file:
                data = json.load(file)
        except (FileNotFoundError):
            return
        except (OSError, json.JSONDecodeError) as e:
            print(f"Warning: cannot read highscores {self.path}: {e}",
                  file=sys.stderr
                  )
            return
        if not isinstance(data, list):
            print(f"Warning: {self.path} should be a list.",
                  file=sys.stderr)
            return
        for item in data:
            if not isinstance(item, dict):
                continue
            name = item.get("name")
            score = item.get("score")
            if (isinstance(name, str)
                    and self.is_valid_name(name)
                    and type(score) is int
                    and score >= 0):
                self.entries.append(HighscoreEntry(name, score))
        self.entries.sort(key=lambda e: e.score, reverse=True)
        del self.entries[MAX_ENTRIES:]

    def is_highscore(self, score: int) -> bool:
        """Return True if score would enter the table.

        Args:
            score: Final score of a game.

        Returns:
            True if the score is positive and beats the 10th score
            (or the table is not full).
        """
        if score <= 0:
            return False
        if len(self.entries) < MAX_ENTRIES:
            return True
        return score > self.entries[-1].score

    def add(self, name: str, score: int) -> bool:
        """Insert a score, keep the table sorted and at most 10 entries.

        Args:
            name: Player's name.
            score: Score to insert.

        Returns:
            True if the score was added.
        """
        if not self.is_valid_name(name) or not self.is_highscore(score):
            return False
        self.entries.append(HighscoreEntry(name, score))
        self.entries.sort(key=lambda e: e.score, reverse=True)
        del self.entries[MAX_ENTRIES:]
        return True

    def save(self) -> bool:
        """Write the table to the file.

        Returns:
            True if the file was written, False if it failed.
        """
        data = [{"name": e.name, "score": e.score}
                for e in self.entries]
        try:
            os.makedirs(os.path.dirname(self.path) or ".", exist_ok=True)
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except OSError as e:
            print(f"Warning: cannot save highscores to {self.path}"
                  f": {e}", file=sys.stderr)
            return False
        return True
