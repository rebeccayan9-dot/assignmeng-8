"""GridWorld class for grid world navigation."""

from typing import Optional, Set
from grid_world.position import Position


class GridWorld:
    """Represents a 2D grid world with walls, start, and goal positions.

    Attributes:
        rows: Number of rows in the grid
        cols: Number of columns in the grid
        walls: Set of positions that are walls
        start: Starting position
        goal: Goal position
    """

    def __init__(
        self,
        rows: int,
        cols: int,
        walls: Optional[Set[Position]] = None,
        start: Optional[Position] = None,
        goal: Optional[Position] = None,
    ):
        """Initialize a grid world.

        Args:
            rows: Number of rows in the grid
            cols: Number of columns in the grid
            walls: Set of wall positions (default: empty set)
            start: Starting position (default: (0, 0))
            goal: Goal position (default: (rows-1, cols-1))
        """
        self.rows = rows
        self.cols = cols
        self.walls = walls if walls is not None else set()
        self.start = start if start is not None else Position(0, 0)
        self.goal = goal if goal is not None else Position(rows - 1, cols - 1)

    def in_bounds(self, pos: Position) -> bool:
        """Check if a position is within the grid boundaries.

        Args:
            pos: Position to check

        Returns:
            True if position is within bounds, False otherwise
        """
        return 0 <= pos.row < self.rows and 0 <= pos.col < self.cols

    def passable(self, pos: Position) -> bool:
        """Check if a position is passable (not a wall).

        Args:
            pos: Position to check

        Returns:
            True if position is not a wall, False otherwise
        """
        return pos not in self.walls

    def render(self, path: Optional[list[Position]] = None, agent_pos: Optional[Position] = None) -> str:
        """Render the grid world as a string.

        Args:
            path: Optional list of positions to mark on the grid
            agent_pos: Optional agent position to mark on the grid

        Returns:
            String representation of the grid world
        """
        path_set = set(path) if path else set()
        grid = []

        for r in range(self.rows):
            row_str = []
            for c in range(self.cols):
                pos = Position(r, c)
                if agent_pos and pos == agent_pos:
                    row_str.append('A')
                elif pos == self.start:
                    row_str.append('S')
                elif pos == self.goal:
                    row_str.append('G')
                elif pos in self.walls:
                    row_str.append('█')
                elif pos in path_set:
                    row_str.append('·')
                else:
                    row_str.append(' ')
            grid.append(' '.join(row_str))

        return '\n'.join(grid)

    def __repr__(self) -> str:
        """Return string representation of the grid world.

        Returns:
            String representation
        """
        return f"GridWorld({self.rows}x{self.cols}, walls={len(self.walls)}, start={self.start}, goal={self.goal})"
