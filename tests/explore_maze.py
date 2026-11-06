# explore_maze.py

import inspect
from mazegenerator import MazeGenerator

def main() -> None:
    generator = MazeGenerator(
        size=(10, 10),
        perfect=False,
        seed=42,
    )

    maze = generator.maze

    print("Maze dimensions: ", len(maze[0]), len(maze))

    for row in maze:
        print(row)
    
    print(inspect.getsource(MazeGenerator.shortest_path.fget))
    print(type(generator.shortest_path))
    print(generator.shortest_path)
    print(len(generator.shortest_path))

if __name__ == "__main__":
    main()