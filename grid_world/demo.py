"""Demo script for grid world navigation."""

import time
from grid_world.position import Position
from grid_world.grid_world import GridWorld
from grid_world.agent import Agent
from grid_world.path import Pathfinder


def demo():
    """Run a demonstration of the grid world navigation system."""
    print("=" * 50)
    print("Grid World Navigation Demo")
    print("=" * 50)
    print()

    # Create a grid world with walls
    rows, cols = 10, 15
    start = Position(0, 0)
    goal = Position(9, 14)

    # Create some walls to make it interesting
    walls = set()
    # Vertical wall
    for r in range(2, 8):
        walls.add(Position(r, 5))
    # Horizontal wall
    for c in range(8, 14):
        walls.add(Position(3, c))
    # Another vertical wall
    for r in range(5, 10):
        walls.add(Position(r, 10))

    world = GridWorld(rows=rows, cols=cols, walls=walls, start=start, goal=goal)

    print(f"Created {world}")
    print()
    print("Legend:")
    print("  S = Start")
    print("  G = Goal")
    print("  █ = Wall")
    print("  · = Path")
    print("  A = Agent")
    print()

    # Display the world
    print("Initial world:")
    print(world.render())
    print()

    # Find path using BFS
    print("Finding path using BFS...")
    pathfinder = Pathfinder(world)
    path = pathfinder.find_path(start, goal)

    if path is None:
        print("No path found!")
        return

    print(f"Path found! Length: {len(path)}, Nodes expanded: {pathfinder.expanded}")
    print()

    # Display world with path
    print("World with path:")
    print(world.render(path=path))
    print()

    # Create an agent and step through the path
    print("Stepping agent through path...")
    print()
    agent = Agent(world, start)

    # Display initial state
    print(f"Step 0: {agent.pos}")
    print(world.render(path=path, agent_pos=agent.pos))
    print()
    time.sleep(0.3)

    # Step through path
    for i in range(1, len(path)):
        current_pos = path[i - 1]
        next_pos = path[i]

        # Determine direction
        if next_pos.row < current_pos.row:
            direction = 'up'
        elif next_pos.row > current_pos.row:
            direction = 'down'
        elif next_pos.col < current_pos.col:
            direction = 'left'
        else:
            direction = 'right'

        # Move agent
        success = agent.step(direction)
        if success:
            print(f"Step {i}: {agent.pos} (moved {direction})")
            print(world.render(path=path, agent_pos=agent.pos))
            print()
            time.sleep(0.3)
        else:
            print(f"Failed to move {direction}")
            break

    if agent.pos == goal:
        print("✓ Agent reached the goal!")
    else:
        print("✗ Agent did not reach the goal")

    print()
    print("Demo complete!")


if __name__ == "__main__":
    demo()
