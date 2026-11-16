## mazegenerator seeds the global `random` module
- Found: 2026-11-15, by running the same random walk twice after creating
  a Maze: both runs gave the same path.
- Effect: every later call to `random.*` becomes deterministic (same ghost
  moves, same "random" seeds for levels 2+).
- Mitigation: never use the global `random` module in the game. `Game`
  owns one `random.Random()` instance and passes it to the objects that
  need randomness.
