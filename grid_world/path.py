"""Pathfinder class for grid world navigation using BFS."""

from collections import deque
from typing import Optional
from grid_world.grid_world import GridWorld
from grid_world.position import Position


class Pathfinder:
    """Pathfinder using Breadth-First Search (BFS) to find shortest paths.

    Attributes:
        world: The grid world to search in
        expanded: Number of nodes expanded in the last search
    """

    def __init__(self, world: GridWorld):
        """Initialize a pathfinder for a grid world.

        Args:
            world: The grid world to search in
        """
        self.world = world
        self.expanded = 0

    def find_path(self, start: Position, goal: Position) -> Optional[list[Position]]:
        """Find the shortest path from start to goal using BFS.

        Args:
            start: Starting position
            goal: Goal position

        Returns:
            List of positions representing the path from start to goal (inclusive),
            or None if no path exists
        """
        self.expanded = 0

        # Check if start and goal are valid
        if not self.world.in_bounds(start) or not self.world.passable(start):
            return None
        if not self.world.in_bounds(goal) or not self.world.passable(goal):
            return None

        # BFS initialization
        queue = deque([start])
        visited = {start}
        parent = {start: None}

        # BFS loop
        while queue:
            current = queue.popleft()
            self.expanded += 1

            # Check if we reached the goal
            if current == goal:
                # Reconstruct path
                path = []
                node = goal
                while node is not None:
                    path.append(node)
                    node = parent[node]
                path.reverse()
                return path

            # Explore neighbors
            for neighbor in current.neighbors_4():
                if (
                    neighbor not in visited
                    and self.world.in_bounds(neighbor)
                    and self.world.passable(neighbor)
                ):
                    visited.add(neighbor)
                    parent[neighbor] = current
                    queue.append(neighbor)

        # No path found
        return None

    def __repr__(self) -> str:
        """Return string representation of the pathfinder.

        Returns:
            String representation
        """
        return f"Pathfinder(expanded={self.expanded})"
