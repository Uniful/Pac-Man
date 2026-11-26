#!/usr/bin/env bash
# Rebuild the downloadable Linux Pac-Man bundle from the project root.
set -euo pipefail
cd "$(dirname "$0")"

# IMPORTANT: Linux PyInstaller builds depend on the glibc of the build machine.
# Build on Ubuntu 22.04 / glibc 2.35 (or an older compatible environment)
# to support the École 42 campus computers. Running on newer glibc alone
# does NOT make a portable bundle for older computers.
required_max="2.35"
current_glibc="$(getconf GNU_LIBC_VERSION | awk '{print $2}')"
echo "Building Pac-Man on glibc ${current_glibc} (target: <= ${required_max})"
if [ "$(printf '%s\n' "$required_max" "$current_glibc" | sort -V | tail -n 1)" != "$required_max" ]; then
    echo "ERROR: This machine has glibc ${current_glibc}, newer than ${required_max}." >&2
    echo "Build on the campus Ubuntu computer instead, then upload that ZIP." >&2
    exit 1
fi

# Build a one-directory executable. All Python dependencies are bundled.
uv sync --locked
uv run --locked pyinstaller --noconfirm --clean --onedir --name PacMan pac-man.py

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
PAC-MAN (Linux edition)

Extract the ZIP archive. Open a terminal in the extracted PacMan folder,
then run:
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
