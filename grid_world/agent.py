"""Agent class for grid world navigation."""

from typing import Optional
from grid_world.grid_world import GridWorld
from grid_world.position import Position


class Agent:
    """Represents an agent that can navigate in a grid world.

    Attributes:
        world: The grid world the agent operates in
        pos: Current position of the agent
        initial_pos: Initial position for resetting
    """

    def __init__(self, world: GridWorld, pos: Optional[Position] = None):
        """Initialize an agent in a grid world.

        Args:
            world: The grid world the agent operates in
            pos: Initial position (default: world's start position)
        """
        self.world = world
        self.initial_pos = pos if pos is not None else world.start
        self.pos = self.initial_pos

    def can_move_to(self, pos: Position) -> bool:
        """Check if the agent can move to a given position.

        Args:
            pos: Position to check

        Returns:
            True if position is valid (in bounds and passable), False otherwise
        """
        return self.world.in_bounds(pos) and self.world.passable(pos)

    def step(self, direction: str) -> bool:
        """Move the agent one step in the given direction.

        Args:
            direction: Direction to move ('up', 'down', 'left', 'right')

        Returns:
            True if move was successful, False otherwise

        Raises:
            ValueError: If direction is not valid
        """
        direction_map = {
            'up': Position(self.pos.row - 1, self.pos.col),
            'down': Position(self.pos.row + 1, self.pos.col),
            'left': Position(self.pos.row, self.pos.col - 1),
            'right': Position(self.pos.row, self.pos.col + 1),
        }

        if direction not in direction_map:
            raise ValueError(f"Invalid direction: {direction}. Must be 'up', 'down', 'left', or 'right'")

        new_pos = direction_map[direction]

        if self.can_move_to(new_pos):
            self.pos = new_pos
            return True
        return False

    def reset(self) -> None:
        """Reset the agent to its initial position."""
        self.pos = self.initial_pos

    def __repr__(self) -> str:
        """Return string representation of the agent.

        Returns:
            String representation
        """
        return f"Agent(pos={self.pos})"
