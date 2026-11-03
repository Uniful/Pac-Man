# loader.py

import json
from pathlib import Path
from typing import Any


def load_config(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        lines = f.readlines()

    # Remove comment lines
    # If you want accurate line numbers in JSONDecodeError, 
    # replace comments with blank lines instead
    # "\n" keep the line as empty to preserve n of line
    # lstrip to remove leading spaces, comments may be indented:
    clean_lines = [
        "\n" if line.lstrip().startswith("#") else line
        for line in lines
    ]

    # json.loads(text) parses JSON from a string.
    return json.loads("".join(clean_lines))