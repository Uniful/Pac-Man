"""Load and validate the game configuration (JSON with comments)."""

import sys
import json
from dataclasses import dataclass, field


DEFAULT_WIDTH = 14
DEFAULT_HEIGHT = 10
DEFAULT_HIGHSCORE_FILENAME = "high_scores.json"
DEFAULT_LIVES = 3
DEFAULT_POINTS_PER_PACGUM = 10
DEFAULT_POINTS_PER_SUPER_PACGUM = 50
DEFAULT_POINTS_PER_GHOST = 200
DEFAULT_SEED = 42
DEFAULT_LEVEL_MAX_TIME = 90
DEFAULT_EDIBLE_DURATION = 7
DEFAULT_GHOST_RESPAWN_DELAY = 5
DEFAULT_PLAYER_MOVE_INTERVAL = 150
DEFAULT_GHOST_MOVE_INTERVAL = 750

MIN_WIDTH = 5
MAX_WIDTH = 100
MIN_HEIGHT = 5
MAX_HEIGHT = 100
MIN_LIVES = 1
MAX_LIVES = 10
MIN_POINTS = 0
MAX_POINTS = 500
MIN_SEED = 0
MAX_SEED = 2_147_483_647
MIN_LEVEL_MAX_TIME = 10
MAX_LEVEL_MAX_TIME = 180
MIN_LEVELS = 10
MIN_EDIBLE_DURATION = 1
MAX_EDIBLE_DURATION = 30
MIN_GHOST_RESPAWN_DELAY = 1
MAX_GHOST_RESPAWN_DELAY = 30
MIN_MOVE_INTERVAL = 50
MAX_MOVE_INTERVAL = 1000


@dataclass
class LevelConfig:
    """Size of one level."""

    width: int = DEFAULT_WIDTH
    height: int = DEFAULT_HEIGHT


@dataclass
class Config:
    """Validated game configuration."""

    highscore_filename: str = DEFAULT_HIGHSCORE_FILENAME
    lives: int = DEFAULT_LIVES
    points_per_pacgum: int = DEFAULT_POINTS_PER_PACGUM
    points_per_super_pacgum: int = DEFAULT_POINTS_PER_SUPER_PACGUM
    points_per_ghost: int = DEFAULT_POINTS_PER_GHOST
    seed: int = DEFAULT_SEED
    level_max_time: int = DEFAULT_LEVEL_MAX_TIME
    level: list[LevelConfig] = field(default_factory=list)
    edible_duration: int = DEFAULT_EDIBLE_DURATION
    ghost_respawn_delay: int = DEFAULT_GHOST_RESPAWN_DELAY
    player_move_interval: int = DEFAULT_PLAYER_MOVE_INTERVAL
    ghost_move_interval: int = DEFAULT_GHOST_MOVE_INTERVAL


class ConfigLoader:
    """Load, clean, parse and validate a JSON config file."""

    def __init__(self, path: str) -> None:
        """Store the config path and prepare empty data and warnings.

        Args:
            path: Path of the JSON file.
        """
        self.path = path
        self.data: dict[str, object] = {}
        self.warnings: list[str] = []

    def load(self) -> Config | None:
        """Read, clean, parse and validate the config file.

        Returns:
            A validated Config or None if the file cannot be read or
            is not a valid JSON.
        """
        content = self._read_text()
        if content is None:
            return None
        cleaned = self._strip_comments(content)
        parsed = self._parse_json(cleaned)
        if parsed is None:
            return None
        self.data = parsed
        return self._build_config()

    def _read_text(self) -> str | None:
        """Read a text file and return its content.

        Returns:
            The file content, or None if it could not be read.
        """
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                content = f.read()
                return content
        except FileNotFoundError:
            print(f"Error: '{self.path}' does not exist", file=sys.stderr)
            return None
        except PermissionError:
            print(f"Error: '{self.path}' permission denied", file=sys.stderr)
            return None
        except UnicodeDecodeError:
            print(f"Error: '{self.path}' is not a UTF-8 text file",
                  file=sys.stderr)
            return None
        except IsADirectoryError:
            print(f"Error: '{self.path}' is a directory instead of a file",
                  file=sys.stderr)
            return None
        except OSError as e:
            print(f"Error: cannot read '{self.path}': {e}", file=sys.stderr)
            return None

    @staticmethod
    def _strip_comments(text: str) -> str:
        """Replace comment lines with empty lines.

        Args:
            text: Content of the json file.

        Returns:
            The content with comment lines emptied, same number of lines.
        """
        result: list[str] = []
        for line in text.splitlines():
            stripped = line.lstrip()
            if stripped.startswith("#") or stripped.startswith("//"):
                result.append("")
            else:
                result.append(line)
        return "\n".join(result)

    @staticmethod
    def _parse_json(text: str) -> dict[str, object] | None:
        """Parse cleaned config text into a dictionary.

        Args:
            text: Config content without comments.

        Returns:
            The parsed dictionary, or None if the JSON file is invalid.
        """
        try:
            data = json.loads(text)
        except json.JSONDecodeError as e:
            print(f"Error: invalid JSON at line {e.lineno}, "
                  f"column {e.colno}, {e.msg}", file=sys.stderr)
            return None
        if not isinstance(data, dict):
            print("Error: config must be a JSON object ({...})",
                  file=sys.stderr)
            return None
        return data

    def _warn(self, message: str) -> None:
        """Print a config warning to stderr
        and keep it in self.warnings.

        Args:
            message: description of the problem and the action taken.
        """
        self.warnings.append(message)
        print(f"Warning: {message}", file=sys.stderr)

    def _get_int(
                self,
                data: dict[str, object],
                key: str,
                default: int,
                low: int,
                high: int) -> int:
        """Return a valid integer from the config, or the default.

        Args:
            data: Parsed config dictionary.
            key: Name of the key to read.
            default: Value used if the key is missing,
                has the wrong type or is out of range
            low: Minimum allowed value
            high: Maximum allowed value

        Returns:
            The config value if valid, otherwise the default.
        """
        if key not in data:
            msg = (f"{key}: missing, using default {default}")
            self._warn(msg)
            return default
        val = data[key]
        if isinstance(val, bool) or not isinstance(val, int):
            msg = (
                f"{key}: expected int, got {type(val).__name__}, "
                f"using default {default}"
            )
            self._warn(msg)
            return default
        if not (low <= val <= high):
            msg = (
                f"{key}: {val} is out of range [{low} - {high}], "
                f"using default {default}")
            self._warn(msg)
            return default
        return val

    def _get_str(
            self,
            data: dict[str, object],
            key: str,
            default: str) -> str:
        """Return a valid string from the config, or the default.

        Args:
            data: Parsed config dictionary.
            key: Name of the key to read.
            default: Value used if the key is missing,
                is not a string, or is empty.

        Returns:
            The config value if valid, otherwise the default.
        """
        if key not in data:
            msg = (f"{key}: missing, using default {default}")
            self._warn(msg)
            return default
        val = data[key]
        if not isinstance(val, str) or not val.strip():
            msg = (
                f"{key}: invalid string, using default {default}")
            self._warn(msg)
            return default
        return val

    def _get_levels(self) -> list[LevelConfig]:
        """Return a valid list of levels from the config or the default.

        Returns:
            The valid levels completed with default levels up to MIN_LEVELS.
        """
        levels: list[LevelConfig] = []
        raw = self.data.get("level")
        if raw is None:
            msg = ("levels not provided, using default levels")
            self._warn(msg)
        elif not isinstance(raw, list):
            msg = ("levels: must be a list, using default levels")
            self._warn(msg)
        else:
            for i, item in enumerate(raw):
                if not isinstance(item, dict):
                    msg = (f"levels[{i}]: expected an object, ignored")
                    self._warn(msg)
                    continue
                w = self._get_int(
                    item,
                    "width",
                    DEFAULT_WIDTH,
                    MIN_WIDTH,
                    MAX_WIDTH
                    )
                h = self._get_int(
                    item,
                    "height",
                    DEFAULT_HEIGHT,
                    MIN_HEIGHT,
                    MAX_HEIGHT
                    )
                levels.append(LevelConfig(width=w, height=h))
        if len(levels) < MIN_LEVELS:
            missing = MIN_LEVELS - len(levels)
            msg = (
                f"levels: only {len(levels)} valid, "
                f"adding {missing} default levels"
                )
            self._warn(msg)
            while len(levels) < MIN_LEVELS:
                levels.append(LevelConfig())
        return levels

    def _build_config(self) -> Config:
        """Build a validated Config from the parsed dictionary.

        Returns:
            A config where every missing or invalid value is replaced
                by its default, with at least MIN_LEVELS levels.
        """
        d = self.data
        high_score = self._get_str(
            d,
            "highscore_filename",
            DEFAULT_HIGHSCORE_FILENAME
            )
        lives = self._get_int(
            d,
            "lives",
            DEFAULT_LIVES,
            MIN_LIVES,
            MAX_LIVES
            )
        pacgum = self._get_int(
            d,
            "points_per_pacgum",
            DEFAULT_POINTS_PER_PACGUM,
            MIN_POINTS,
            MAX_POINTS
            )
        super_pacgum = self._get_int(
            d,
            "points_per_super_pacgum",
            DEFAULT_POINTS_PER_SUPER_PACGUM,
            MIN_POINTS,
            MAX_POINTS
            )
        ghosts = self._get_int(
            d,
            "points_per_ghost",
            DEFAULT_POINTS_PER_GHOST,
            MIN_POINTS,
            MAX_POINTS
            )
        seed = self._get_int(
            d,
            "seed",
            DEFAULT_SEED,
            MIN_SEED,
            MAX_SEED,
            )
        max_time = self._get_int(
            d,
            "level_max_time",
            DEFAULT_LEVEL_MAX_TIME,
            MIN_LEVEL_MAX_TIME,
            MAX_LEVEL_MAX_TIME,
            )
        edible = self._get_int(
            d,
            "edible_duration",
            DEFAULT_EDIBLE_DURATION,
            MIN_EDIBLE_DURATION,
            MAX_EDIBLE_DURATION
        )
        respawn = self._get_int(
            d,
            "ghost_respawn_delay",
            DEFAULT_GHOST_RESPAWN_DELAY,
            MIN_GHOST_RESPAWN_DELAY,
            MAX_GHOST_RESPAWN_DELAY
        )
        player_move = self._get_int(
            d,
            "player_move_interval",
            DEFAULT_PLAYER_MOVE_INTERVAL,
            MIN_MOVE_INTERVAL,
            MAX_MOVE_INTERVAL
        )
        ghost_move = self._get_int(
            d,
            "ghost_move_interval",
            DEFAULT_GHOST_MOVE_INTERVAL,
            MIN_MOVE_INTERVAL,
            MAX_MOVE_INTERVAL
        )
        return Config(
            highscore_filename=high_score,
            lives=lives,
            points_per_pacgum=pacgum,
            points_per_super_pacgum=super_pacgum,
            points_per_ghost=ghosts,
            seed=seed,
            level_max_time=max_time,
            level=self._get_levels(),
            edible_duration=edible,
            ghost_respawn_delay=respawn,
            player_move_interval=player_move,
            ghost_move_interval=ghost_move
        )
