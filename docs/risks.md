# Risk Analysis

**Project:** Pac-Man — Ghosts! More Ghosts!  
**Team:** mbouyer and jaockova

This document identifies the main technical and organizational risks encountered or anticipated during development, their possible consequences, and the measures taken to reduce them.

## 1. Risk Summary

| ID | Risk | Impact | Status |
|---|---|---|---|
| R01 | Maze generator modifies global random state | High | Mitigated |
| R02 | Invalid or incomplete configuration | High | Mitigated |
| R03 | Incorrect maze movement or inaccessible cells | High | Partially mitigated |
| R04 | Incorrect game timing | Medium | Mitigated by design |
| R05 | Ghost movement and collision errors | High | Requires final testing |
| R06 | Missing or corrupted highscore file | Medium | Mitigated |
| R07 | Missing graphical assets | High | Requires packaging verification |
| R08 | Packaging and platform compatibility | High | Tested, only for Linux |
| R09 | Integration conflicts between team members | Medium | Managed through GitHub |
| R10 | Limited development time | High | Ongoing |

The statuses describe implemented mitigations and remaining verification work; they do not necessarily indicate that every test has passed.

---

## 2. Identified Risks and Mitigation

### R01 — Maze Generator Modifies Global Random State

**Identified:** 15 November 2026

**Risk:** The provided `mazegenerator` library seeds Python's global `random` module.

**Observation:** After creating a `Maze`, running the same sequence of random movements multiple times produced identical results.

**Impact:**
- Ghost movements could become unintentionally deterministic.
- Random seeds used for later levels could repeat.
- Gameplay would become less varied.

**Mitigation:**

The game does not rely on the global `random` module for gameplay randomness.

Instead, `Game` creates an independent random generator:

```python
self.rng = random.Random()
```

This generator is used for subsequent level seeds and passed to ghosts for their movement decisions.

**Status:** Mitigated.

### R02 — Invalid or Incomplete Configuration

**Risk:** The configuration file may contain missing fields, invalid values, incorrect types or invalid JSON syntax.

**Impact:**
- The game could crash during initialization.
- Invalid dimensions could prevent maze generation.
- Incorrect timing values could make gameplay impossible.

**Mitigation:**

The `ConfigLoader` class validates configuration values individually.

Where supported, invalid or missing values are replaced with defaults and warnings are displayed.

Unreadable files and invalid JSON are reported as errors, preventing the game from starting with an unusable configuration.

**Status:** Mitigated by configuration validation.

### R03 — Incorrect Maze Movement or Inaccessible Cells

**Risk:** Incorrect interpretation of wall bitmasks could allow Pac-Man or ghosts to move through walls or outside the maze.

Additionally, maze generation could produce isolated cells containing unreachable pacgums.

**Impact:**
- Invalid character movement.
- Gameplay inconsistencies.
- Levels that cannot be completed.

**Mitigation:**

The `Maze` class represents walls using bitmasks and centralizes movement validation in `can_move()`.

Movement is permitted only when:
- Both cells are within maze boundaries.
- The current cell has no wall in the requested direction.
- The neighboring cell has no wall in the opposite direction.

Regular pacgums are placed only in cells that have at least one valid movement direction.

**Remaining risk:** A cell having an open movement direction does not necessarily guarantee that it is reachable from Pac-Man's starting position. This would require an additional connectivity check or test.

**Status:** Partially mitigated.

### R04 — Incorrect Game Timing

**Risk:** Movement and game timers could depend on the computer's rendering speed.

**Impact:**
- Pac-Man or ghosts could move faster or slower depending on system performance.
- Power-up durations could become inconsistent.
- The level countdown could be inaccurate.

**Mitigation:**

The game uses `time.monotonic()` to measure elapsed time.

Separate timers control player movement, ghost movement, the level countdown, and temporary ghost states.

This separates gameplay timing from rendering frequency.

**Status:** Mitigated by design.

### R05 — Ghost Movement and Collision Errors

**Risk:** Ghosts might select invalid directions, move incorrectly while frightened, or interact incorrectly with Pac-Man.

Collisions occurring while characters move between cells could also be missed.

**Impact:**
- Unexpected loss of lives.
- Incorrect scoring.
- Inconsistent ghost behavior.

**Mitigation:**

Ghost movement uses the maze's movement validation and BFS distance maps.

Ghosts have explicitly defined states:
- `NORMAL`
- `FRIGHTENED`
- `EATEN`

The game handles collisions and determines their effects according to ghost state and active cheats.

**Remaining verification:** Test collisions, ghost respawning, frightened-state expiration, and different movement scenarios.

**Status:** Implemented; final testing required.

### R06 — Missing or Corrupted Highscore File

**Risk:** The highscore file may not exist, may contain invalid JSON, or may contain malformed entries.

**Impact:**
- Scores could fail to load.
- Invalid entries could appear in the leaderboard.
- Saving could fail because of file permissions.

**Mitigation:**

The `HighscoreTable` class:
- Starts with an empty table if the file is missing.
- Handles JSON parsing errors.
- Rejects invalid entries.
- Sorts valid scores.
- Keeps only the ten highest scores.
- Creates the destination directory when saving.

File-access errors are reported without crashing the game.

**Status:** Mitigated.

### R07 — Missing Graphical Assets

**Risk:** The game relies on external PNG files stored in `assets/`.

If files are missing or the game is launched from an unexpected working directory, Pygame may fail to load the images.

**Impact:** The game may fail to initialize its graphical interface.

**Mitigation:**

Assets are kept in a dedicated directory and loaded during initialization.

The source-code version is launched from the project root, where the relative paths are valid.

**Remaining verification:** Ensure all graphical assets are included and correctly located in the packaged version.

**Status:** Requires packaging verification.

### R08 — Packaging and Platform Compatibility

**Risk:** A game that runs correctly in the development environment may fail when distributed as a standalone application.

Possible causes include:
- Missing dependencies.
- Incorrect resource paths.
- Missing configuration files.
- Highscore files stored in non-writable locations.
- Differences between operating systems.

**Impact:** Evaluators may be unable to install or launch the game.

**Mitigation plan:**

Use PyInstaller to create a standalone executable.

Include the required assets, configuration and instructions.

Test the packaged game independently of the development environment.

Keep the packaging script or specification in the repository root so the build can be regenerated during evaluation.

**Status:** Mitigated.

### R09 — Integration Conflicts Between Team Members

**Risk:** Two developers working on related modules may introduce incompatible interfaces or conflicting changes.

**Impact:**
- Merge conflicts.
- Broken functionality after integration.
- Additional debugging work.

**Mitigation:**

The team uses:
- Separate Git branches for individual features.
- GitHub Issues to organize responsibilities.
- Pull Requests to review and integrate changes.
- A shared main branch containing integrated features.

Modules were designed with separate responsibilities to reduce overlapping work.

**Status:** Managed through the GitHub workflow.

### R10 — Limited Development Time

**Risk:** The project includes many mandatory features, documentation requirements, tests and deployment tasks.

**Impact:**
- Incomplete functionality.
- Insufficient testing.
- Missing documentation.
- Delayed packaging.

**Mitigation:**

The team prioritized mandatory requirements and divided work between the two members.

GitHub Projects was used to track progress and identify unfinished tasks.

Optional features, such as sound effects and additional graphical enhancements, were postponed/declined to prioritize core gameplay and required deliverables.

**Status:** Ongoing until project submission.

---

## 3. Risk Monitoring

Risks were identified during implementation, testing and integration.

Problems requiring code changes were handled through the team's GitHub workflow.

The project-management documents and GitHub Issues provide additional evidence of development progress and problem resolution.