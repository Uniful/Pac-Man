## Installation

### Requirements

- Python 3.10 or newer
- [uv](https://docs.astral.sh/uv/) — Python package and dependency manager
- Make

### Setup

Clone the repository and navigate to the project directory:

```bash
git clone <repository-url> pacman
cd pacman
```

Install all dependencies:

```bash
make install
```

This command creates a virtual environment (`.venv/`) and installs the dependencies specified in `pyproject.toml`, using the versions recorded in `uv.lock`.

The required **A-Maze-ing maze generator** is provided as a wheel in `vendor/` and is installed automatically. No manual installation is necessary.

### Run the game

```bash
make run
```

Alternatively:

```bash
uv run python pac-man.py config.json
```

Alternatively:
```bash
source .venv/bin/activate
python pac-man.py config.json
```

### Development

Run the code quality checks:

```bash
make lint
```

### Reproducibility

The repository includes `pyproject.toml`, `uv.lock`, and the maze generator wheel to ensure consistent dependency installation across different machines.

The virtual environment (`.venv/`) is generated locally and is not included in the repository.

## Notes:
The configuration file must have a .json extension. Lines starting with # or // are comments. Inline and block comments are not supported.

There is no pacgum key: pacgums are placed on every reachable cell of the maze.