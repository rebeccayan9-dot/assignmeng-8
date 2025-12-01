"""Unit tests for Agent class."""

import unittest
from grid_world.grid_world import GridWorld
from grid_world.agent import Agent
from grid_world.position import Position


class TestAgent(unittest.TestCase):
    """Test cases for the Agent class."""

    def setUp(self):
        """Set up test fixtures."""
        # Create a simple 5x5 world with one wall
        walls = {Position(2, 2)}
        self.world = GridWorld(5, 5, walls=walls)

    def test_init_default(self):
        """Test agent initialization with default position."""
        agent = Agent(self.world)
        self.assertEqual(agent.pos, self.world.start)
        self.assertEqual(agent.initial_pos, self.world.start)

    def test_init_custom(self):
        """Test agent initialization with custom position."""
        custom_pos = Position(3, 3)
        agent = Agent(self.world, pos=custom_pos)
        self.assertEqual(agent.pos, custom_pos)
        self.assertEqual(agent.initial_pos, custom_pos)

    def test_can_move_to_valid(self):
        """Test checking valid moves."""
        agent = Agent(self.world)

        # Valid position
        self.assertTrue(agent.can_move_to(Position(1, 1)))

    def test_can_move_to_wall(self):
        """Test checking move to wall."""
        agent = Agent(self.world)

        # Wall position
        self.assertFalse(agent.can_move_to(Position(2, 2)))

    def test_can_move_to_out_of_bounds(self):
        """Test checking move out of bounds."""
        agent = Agent(self.world)

        # Out of bounds
        self.assertFalse(agent.can_move_to(Position(-1, 0)))
        self.assertFalse(agent.can_move_to(Position(0, -1)))
        self.assertFalse(agent.can_move_to(Position(5, 0)))
        self.assertFalse(agent.can_move_to(Position(0, 5)))

    def test_step_up(self):
        """Test moving up."""
        agent = Agent(self.world, pos=Position(2, 0))
        success = agent.step('up')

        self.assertTrue(success)
        self.assertEqual(agent.pos, Position(1, 0))

    def test_step_down(self):
        """Test moving down."""
        agent = Agent(self.world, pos=Position(2, 0))
        success = agent.step('down')

        self.assertTrue(success)
        self.assertEqual(agent.pos, Position(3, 0))

    def test_step_left(self):
        """Test moving left."""
        agent = Agent(self.world, pos=Position(0, 2))
        success = agent.step('left')

        self.assertTrue(success)
        self.assertEqual(agent.pos, Position(0, 1))

    def test_step_right(self):
        """Test moving right."""
        agent = Agent(self.world, pos=Position(0, 2))
        success = agent.step('right')

        self.assertTrue(success)
        self.assertEqual(agent.pos, Position(0, 3))

    def test_step_into_wall(self):
        """Test moving into a wall."""
        agent = Agent(self.world, pos=Position(2, 1))
        success = agent.step('right')

        self.assertFalse(success)
        self.assertEqual(agent.pos, Position(2, 1))  # Position unchanged

    def test_step_out_of_bounds(self):
        """Test moving out of bounds."""
        agent = Agent(self.world, pos=Position(0, 0))
        success = agent.step('up')

        self.assertFalse(success)
        self.assertEqual(agent.pos, Position(0, 0))  # Position unchanged

    def test_step_invalid_direction(self):
        """Test moving in invalid direction."""
        agent = Agent(self.world)

        with self.assertRaises(ValueError):
            agent.step('invalid')

    def test_reset(self):
        """Test resetting agent position."""
        agent = Agent(self.world, pos=Position(1, 1))
        agent.step('right')
        agent.step('down')

        # Position should have changed
        self.assertNotEqual(agent.pos, Position(1, 1))

        # Reset
        agent.reset()
        self.assertEqual(agent.pos, Position(1, 1))


if __name__ == "__main__":
    unittest.main()
