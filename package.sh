#!/usr/bin/env bash
# Rebuild the downloadable Linux Pac-Man bundle from the project root.
set -euo pipefail
cd "$(dirname "$0")"

# Build a one-directory executable. All Python dependencies are bundled.
uv run pyinstaller --noconfirm --clean --onedir --name PacMan pac-man.py

# Your game loads assets/ and config.json relative to the current directory,
# so place these beside the executable and launch from that directory.
cp -a assets dist/PacMan/assets
cp config.json dist/PacMan/config.json
mkdir -p dist/PacMan/data
printf '[]\n' > dist/PacMan/data/leaderboard.json

cat > dist/PacMan/run.sh <<'LAUNCH'
#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
exec ./PacMan config.json
LAUNCH
chmod +x dist/PacMan/run.sh

cat > dist/PacMan/README.txt <<'INSTRUCTIONS'
PAC-MAN — ÉCOLE 42 PROJECT (Linux edition)

LINUX INSTALLATION
1. Extract PacMan-linux.zip.
2. Open a terminal in the PacMan directory.
3. Run:
   chmod +x run.sh
   ./run.sh

Controls:
    Arrow keys - move Pac-Man (Up/Down select menu items)
    Enter      - confirm menu choice / enter highscore
    Space      - pause or resume gameplay
    Escape     - return to menu while paused
    1          - toggle invincibility
    2          - freeze/unfreeze ghosts
    3          - faster movement
    4          - skip level
    5          - add a life

Options/configuration:
    Edit config.json before starting the game to adjust maze sizes,
    number of lives, movement speeds, score values and level time.
    The game saves highscores in data/leaderboard.json.

For Linux only. This build is not for Windows or macOS.
INSTRUCTIONS

python3 - <<'PY'
import shutil
from pathlib import Path
archive = shutil.make_archive(str(Path('dist/PacMan-linux')), 'zip', root_dir='dist', base_dir='PacMan')
print(f'Created: {archive}')
PY
