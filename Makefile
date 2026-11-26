install:
	@echo "Installing dependencies..."
	uv sync --locked
# --locked: install the dependencies exactly as
# specified in uv.lock, without changing the lockfile

run:
	@echo "Running the main script..."
	uv run python pac-man.py config.json

debug:
	@echo "Running in debug mode..."
	uv run python -m pdb pac-man.py config.json

clean:
	@echo "Cleaning up cache..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
# find .	Start searching from current directory
# -type d	Only find directories (not files)
# -name "__pycache__"	Only find folders named exactly __pycache__
# -exec rm -rf {} +	Add + all found folders and delete them at the same time
# {} is a placeholder for a name file e.g. src/__pycache__
# 2>/dev/null	Hide error messages
# || true	Don't fail if nothing found
# Why not rm -rf __pycache__ .mypy_cache .pytest_cache ? 
#     rm -rf __pycache__ deletes __pycache__ ONLY in the current directory
#     find command deletes __pycache__ in ALL subdirectories, also in llm_sdk

fclean: clean
	@echo "Cleaning up virtual environment and build files..."
	rm -rf .venv build dist PacMan.spec

reset-scores:
	rm -rf data/

lint:
	echo "Running flake8..."
	uv run flake8 . --exclude=.venv
	echo "Running mypy..."
	uv run mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	@echo "Running flake8..."
	uv run flake8 src
	@echo "Running mypy --strict..." 
	uv run mypy src --strict

test:
	uv run pytest

.PHONY: install run debug clean fclean lint lint-strict reset-scores
