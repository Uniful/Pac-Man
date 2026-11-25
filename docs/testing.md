# Testing

## Automated Tests

We used **pytest** to test individual components of the game.

| Component | Tested by |
|---|---|
| Maze generation and movement validation | Jana |
| Configuration loading and validation | Mickael |
| Renderer | Jana |
| Cheat mode | Mickael |
| Directions | Mickael |
| Ghost behavior | Mickael |
| Highscore system | Mickael |
| Pathfinding (BFS) | Mickael |

Tests cover valid inputs, invalid values, boundary conditions, and expected behavior where applicable.

## Running Tests

From the project root:

```bash
make test
```

Alternatively:

```bash
uv run pytest
```

## Manual Testing

The integrated game was also tested manually to check gameplay, menus, player movement, collisions, scoring, and level progression.

## Testing Strategy

Automated tests verify individual components, while manual testing checks that the components work together in the complete game.