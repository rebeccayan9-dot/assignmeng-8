# Grid World Navigation

A simple grid world navigation system implementing BFS pathfinding in Python.

## Overview

This project provides a framework for navigating 2D grid worlds with obstacles. It includes:
- Position representation and neighbor generation
- Grid world with customizable walls, start, and goal
- Agent that can move through the grid
- BFS-based pathfinder for finding shortest paths
- Visualization of the grid, paths, and agent movement

## Project Structure

```
grid_world/
├── position.py          # Position class with neighbors and hashing
├── grid_world.py        # GridWorld class with walls and rendering
├── agent.py             # Agent class for movement
├── path.py              # Pathfinder class using BFS
├── demo.py              # Demonstration script
├── README.md            # This file
└── tests/               # Unit tests
    ├── test_position.py
    ├── test_grid_world.py
    ├── test_agent.py
    └── test_bfs.py
```

## Installation

No external dependencies required! Uses only Python standard library.

```bash
# Clone or navigate to the project directory
cd grid_world
```

## Usage

### Running the Demo

```bash
python -m grid_world.demo
```

This will:
1. Create a 10x15 grid world with walls
2. Find the shortest path from start to goal using BFS
3. Visualize the path on the grid
4. Step an agent through the path with animation

### Basic Example

```python
from grid_world.position import Position
from grid_world.grid_world import GridWorld
from grid_world.agent import Agent
from grid_world.path import Pathfinder

# Create a grid world
world = GridWorld(rows=10, cols=10)

# Add some walls
world.walls.add(Position(5, 5))
world.walls.add(Position(5, 6))

# Find a path
pathfinder = Pathfinder(world)
path = pathfinder.find_path(world.start, world.goal)

if path:
    print(f"Found path of length {len(path)}")
    print(f"Expanded {pathfinder.expanded} nodes")
    print(world.render(path=path))

# Move an agent
agent = Agent(world)
agent.step('right')
agent.step('down')
print(f"Agent is at {agent.pos}")
```

## Running Tests

```bash
# Run all tests
python -m unittest discover grid_world/tests

# Run specific test file
python -m unittest grid_world.tests.test_position
python -m unittest grid_world.tests.test_grid_world
python -m unittest grid_world.tests.test_agent
python -m unittest grid_world.tests.test_bfs

# Run with verbose output
python -m unittest discover grid_world/tests -v
```

## Components

### Position

Represents a position in the grid with row and column coordinates.

- `neighbors_4()`: Returns 4 cardinal neighbors (up, down, left, right)
- Supports equality checking and hashing for use in sets/dicts

### GridWorld

Represents the 2D grid environment.

- `in_bounds(pos)`: Check if position is within grid boundaries
- `passable(pos)`: Check if position is not a wall
- `render(path, agent_pos)`: Visualize the grid with optional path and agent

Symbols:
- `S`: Start position
- `G`: Goal position
- `█`: Wall
- `·`: Path
- `A`: Agent
- ` `: Empty space

### Agent

An entity that can navigate the grid world.

- `step(direction)`: Move in a direction ('up', 'down', 'left', 'right')
- `can_move_to(pos)`: Check if a position is valid
- `reset()`: Reset to initial position

### Pathfinder

Finds shortest paths using Breadth-First Search (BFS).

- `find_path(start, goal)`: Returns list of positions from start to goal
- `expanded`: Number of nodes explored in the last search

## Assignment Instructions

This project demonstrates:
1. Object-oriented design with clear class responsibilities
2. BFS algorithm implementation for shortest path finding
3. Grid-based world representation and navigation
4. Comprehensive unit testing
5. Clean code organization and documentation

### Key Concepts

- **Position**: Immutable coordinate representation with neighbor generation
- **GridWorld**: Environment with boundaries and obstacles
- **Agent**: Entity that moves according to rules
- **Pathfinding**: BFS algorithm for optimal path discovery

### Extensions

Consider extending this project with:
- A* pathfinding with heuristics
- Diagonal movement (8-way instead of 4-way)
- Different terrain types with movement costs
- Multiple agents
- Dynamic obstacles
- Larger grid worlds with procedural generation

## License

Educational project for learning grid-based pathfinding.
