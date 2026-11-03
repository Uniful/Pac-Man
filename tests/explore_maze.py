# explore_maze.py

from mazegenerator import MazeGenerator

def main() -> None:
    generator = MazeGenerator(
        size=(20, 20),
        perfect=False,
        seed=42,
    )

    maze = generator.maze

    print("Maze dimensions: ", len(maze[0]), len(maze))

    for row in maze:
        print(row)

if __name__ == "__main__":
    main()